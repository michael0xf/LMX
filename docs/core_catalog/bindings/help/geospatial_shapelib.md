# geospatial:shapelib — method reference

Pinned source version: `1.6.3`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e62ed04d199d72a8"></a>
## `DBFAddField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `pszFieldName` | `const char *` | Parameter of the source C declaration. |
| `eType` | `DBFFieldType` | Parameter of the source C declaration. |
| `nWidth` | `int` | Parameter of the source C declaration. |
| `nDecimals` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFAddField(hDBF := input_hDBF; pszFieldName := input_pszFieldName; eType := input_eType; nWidth := input_nWidth; nDecimals := input_nDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:505](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L505) · [dbfcreate.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6311a53e49a54560"></a>
## `DBFAddNativeFieldType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `pszFieldName` | `const char *` | Parameter of the source C declaration. |
| `chType` | `char` | Parameter of the source C declaration. |
| `nWidth` | `int` | Parameter of the source C declaration. |
| `nDecimals` | `int` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFAddNativeFieldType ( DBFHandle hDBF , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFAddNativeFieldType(hDBF := input_hDBF; pszFieldName := input_pszFieldName; chType := input_chType; nWidth := input_nWidth; nDecimals := input_nDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:508](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f2143ce33fd2ba06"></a>
## `DBFAlterFieldDefn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `pszFieldName` | `const char *` | Parameter of the source C declaration. |
| `chType` | `char` | Parameter of the source C declaration. |
| `nWidth` | `int` | Parameter of the source C declaration. |
| `nDecimals` | `int` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFAlterFieldDefn ( DBFHandle psDBF , int iField , const char * pszFieldName , char chType , int nWidth , int nDecimals )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFAlterFieldDefn(psDBF := input_psDBF; iField := input_iField; pszFieldName := input_pszFieldName; chType := input_chType; nWidth := input_nWidth; nDecimals := input_nDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:516](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L516)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_118b2ecd01496d0c"></a>
## `DBFCloneEmpty`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |
| `pszFilename` | `const char *` | Parameter of the source C declaration. |

```c
DBFHandle SHPAPI_CALL DBFCloneEmpty ( const DBFHandle psDBF , const char * pszFilename )
```

**Native result:** `DBFHandle`.

**Call shape:**

```lm2
geo\shapelib\DBFCloneEmpty(psDBF := input_psDBF; pszFilename := input_pszFilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:566](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L566)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69b74a21db160888"></a>
## `DBFClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFClose(hDBF := input_hDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:569](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L569) · [dbfadd.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43432f4ea6b843f3"></a>
## `DBFCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszDBFFile` | `const char *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFCreate(pszDBFFile := input_pszDBFFile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:496](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L496) · [dbfcreate.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfcreate.c#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f800c34a0e6a274"></a>
## `DBFCreateEx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszDBFFile` | `const char *` | Parameter of the source C declaration. |
| `pszCodePage` | `const char *` | Parameter of the source C declaration. |

```c
DBFHandle SHPAPI_CALL DBFCreateEx ( const char * pszDBFFile , const char * pszCodePage )
```

**Native result:** `DBFHandle`.

**Call shape:**

```lm2
geo\shapelib\DBFCreateEx(pszDBFFile := input_pszDBFFile; pszCodePage := input_pszCodePage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:497](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbbc9d39eeb277e8"></a>
## `DBFCreateLL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszDBFFile` | `const char *` | Parameter of the source C declaration. |
| `pszCodePage` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
DBFHandle SHPAPI_CALL DBFCreateLL ( const char * pszDBFFile , const char * pszCodePage , const SAHooks * psHooks )
```

**Native result:** `DBFHandle`.

**Call shape:**

```lm2
geo\shapelib\DBFCreateLL(pszDBFFile := input_pszDBFFile; pszCodePage := input_pszCodePage; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:499](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L499)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e112e7e5653669c7"></a>
## `DBFDeleteField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFDeleteField ( DBFHandle hDBF , int iField )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFDeleteField(hDBF := input_hDBF; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:512](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L512)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ad92e988e9cfd97"></a>
## `DBFGetCodePage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |

```c
const char SHPAPI_CALL1 ( * ) DBFGetCodePage ( const DBFHandle psDBF )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:573](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L573)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf7b23ed3f7790a9"></a>
## `DBFGetFieldCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFGetFieldCount(psDBF := input_psDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:503](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L503) · [dbfadd.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d524bfcb5be7ea8c"></a>
## `DBFGetFieldIndex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |
| `pszFieldName` | `const char *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFGetFieldIndex ( const DBFHandle psDBF , const char * pszFieldName )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFGetFieldIndex(psDBF := input_psDBF; pszFieldName := input_pszFieldName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:524](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L524)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd4e9e59dd08320b"></a>
## `DBFGetFieldInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `pszFieldName` | `char *` | Parameter of the source C declaration. |
| `pnWidth` | `int *` | Parameter of the source C declaration. |
| `pnDecimals` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFGetFieldInfo(psDBF := input_psDBF; iField := input_iField; pszFieldName := input_pszFieldName; pnWidth := input_pnWidth; pnDecimals := input_pnDecimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:520](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L520) · [dbfadd.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7dd94e292b6d6e8d"></a>
## `DBFGetNativeFieldType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `const DBFHandle` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFGetNativeFieldType(hDBF := input_hDBF; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:571](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L571) · [dbfdump.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8c7fffdff3fb2f1"></a>
## `DBFGetRecordCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFGetRecordCount(psDBF := input_psDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:504](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L504) · [dbfadd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1cd9ebcaca83029b"></a>
## `DBFIsAttributeNULL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `const DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFIsAttributeNULL(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:537](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L537) · [dbfdump.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19f0b0ac9cd76dc8"></a>
## `DBFIsRecordDeleted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `const DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFIsRecordDeleted(psDBF := input_psDBF; iShape := input_iShape)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:562](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L562) · [dbfdump.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ed6d5cb1774045e"></a>
## `DBFMarkRecordDeleted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `bIsDeleted` | `int` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFMarkRecordDeleted ( DBFHandle psDBF , int iShape , int bIsDeleted )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFMarkRecordDeleted(psDBF := input_psDBF; iShape := input_iShape; bIsDeleted := input_bIsDeleted)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:563](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L563)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5bac70c4629dca64"></a>
## `DBFOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszDBFFile` | `const char *` | Parameter of the source C declaration. |
| `pszAccess` | `const char *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFOpen(pszDBFFile := input_pszDBFFile; pszAccess := input_pszAccess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:488](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L488) · [shapefil.h:491](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L491) · [dbfadd.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L29)


<a id="method-capi_ed7a8a5e03b1f371"></a>
## `DBFOpenLL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszDBFFile` | `const char *` | Parameter of the source C declaration. |
| `pszAccess` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
DBFHandle SHPAPI_CALL DBFOpenLL ( const char * pszDBFFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `DBFHandle`.

**Call shape:**

```lm2
geo\shapelib\DBFOpenLL(pszDBFFile := input_pszDBFFile; pszAccess := input_pszAccess; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:493](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfa5338d8e437c00"></a>
## `DBFReadDateAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

```c
SHPDate SHPAPI_CALL DBFReadDateAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `SHPDate`.

**Call shape:**

```lm2
geo\shapelib\DBFReadDateAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:535](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L535)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3510e59544563123"></a>
## `DBFReadDoubleAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFReadDoubleAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:529](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L529) · [dbfdump.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L189)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_716cc2a20e8c852a"></a>
## `DBFReadIntegerAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFReadIntegerAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:527](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L527) · [dbfdump.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6eb346035c2fa30"></a>
## `DBFReadLogicalAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

```c
const char SHPAPI_CALL1 ( * ) DBFReadLogicalAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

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

Source: [shapefil.h:534](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L534) · [dbfdump.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbb4707e8936138d"></a>
## `DBFReadStringAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

```c
const char SHPAPI_CALL1 ( * ) DBFReadStringAttribute ( DBFHandle hDBF , int iShape , int iField )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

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

Source: [shapefil.h:532](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L532) · [dbfdump.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfdump.c#L177)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6f5a02774453f3e"></a>
## `DBFReadTuple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `hEntity` | `int` | Parameter of the source C declaration. |

```c
const char SHPAPI_CALL1 ( * ) DBFReadTuple ( DBFHandle psDBF , int hEntity )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:558](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L558)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0abc0284029bac60"></a>
## `DBFReorderFields`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `panMap` | `const int *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFReorderFields ( DBFHandle psDBF , const int * panMap )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFReorderFields(psDBF := input_psDBF; panMap := input_panMap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:514](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L514)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f93d707183c4eb5"></a>
## `DBFSetLastModifiedDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `nYYSince1900` | `int` | Parameter of the source C declaration. |
| `nMM` | `int` | Parameter of the source C declaration. |
| `nDD` | `int` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL DBFSetLastModifiedDate ( DBFHandle psDBF , int nYYSince1900 , int nMM , int nDD )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\DBFSetLastModifiedDate(psDBF := input_psDBF; nYYSince1900 := input_nYYSince1900; nMM := input_nMM; nDD := input_nDD)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:575](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L575)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_623f678b414e0653"></a>
## `DBFSetWriteEndOfFileChar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `bWriteFlag` | `int` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL DBFSetWriteEndOfFileChar ( DBFHandle psDBF , int bWriteFlag )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\DBFSetWriteEndOfFileChar(psDBF := input_psDBF; bWriteFlag := input_bWriteFlag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:578](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L578)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c5a2d8e9b7ed53a"></a>
## `DBFUpdateHeader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL DBFUpdateHeader ( DBFHandle hDBF )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\DBFUpdateHeader(hDBF := input_hDBF)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:570](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5972e37d939055b3"></a>
## `DBFWriteAttributeDirectly`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `hEntity` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `pValue` | `const void *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFWriteAttributeDirectly ( DBFHandle psDBF , int hEntity , int iField , const void * pValue )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFWriteAttributeDirectly(psDBF := input_psDBF; hEntity := input_hEntity; iField := input_iField; pValue := input_pValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:556](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L556)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b580c8c6eb4a9194"></a>
## `DBFWriteDateAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `dateFieldValue` | `const SHPDate *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFWriteDateAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField; dateFieldValue := input_dateFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:553](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L553) · [dbfadd.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5c0acacfee7701e"></a>
## `DBFWriteDoubleAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `dFieldValue` | `double` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFWriteDoubleAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField; dFieldValue := input_dFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:542](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L542) · [dbfadd.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9293fdbbd018212a"></a>
## `DBFWriteIntegerAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `nFieldValue` | `int` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFWriteIntegerAttribute ( DBFHandle hDBF , int iShape , int iField , int nFieldValue )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFWriteIntegerAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField; nFieldValue := input_nFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:540](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L540)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1fb3a21a8baaaf0"></a>
## `DBFWriteLogicalAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `lFieldValue` | `const char` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFWriteLogicalAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField; lFieldValue := input_lFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:550](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L550) · [dbfadd.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e04316de78b858f3"></a>
## `DBFWriteNULLAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFWriteNULLAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:547](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L547) · [dbfadd.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a6e4069fc0c46fe"></a>
## `DBFWriteStringAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `iField` | `int` | Parameter of the source C declaration. |
| `pszFieldValue` | `const char *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\DBFWriteStringAttribute(hDBF := input_hDBF; iShape := input_iShape; iField := input_iField; pszFieldValue := input_pszFieldValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:544](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L544) · [dbfadd.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/dbfadd.c#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b96a251d6b58187"></a>
## `DBFWriteTuple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psDBF` | `DBFHandle` | Parameter of the source C declaration. |
| `hEntity` | `int` | Parameter of the source C declaration. |
| `pRawTuple` | `const void *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL DBFWriteTuple ( DBFHandle psDBF , int hEntity , const void * pRawTuple )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\DBFWriteTuple(psDBF := input_psDBF; hEntity := input_hEntity; pRawTuple := input_pRawTuple)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:559](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L559)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47bba231084448d8"></a>
## `SASetupDefaultHooks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psHooks` | `SAHooks *` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SASetupDefaultHooks ( SAHooks * psHooks )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SASetupDefaultHooks(psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:154](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8a996e87e68f258"></a>
## `SASetupUtf8Hooks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psHooks` | `SAHooks *` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SASetupUtf8Hooks ( SAHooks * psHooks )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SASetupUtf8Hooks(psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:156](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c3a95578d51f3cf"></a>
## `SBNCloseDiskTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSBN` | `SBNSearchHandle` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SBNCloseDiskTree ( SBNSearchHandle hSBN )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SBNCloseDiskTree(hSBN := input_hSBN)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:405](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L405)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_04ea363aa761df7f"></a>
## `SBNOpenDiskTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszSBNFilename` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree ( const char * pszSBNFilename , const SAHooks * psHooks )
```

**Native result:** `SBNSearchHandle`.

**Call shape:**

```lm2
geo\shapelib\SBNOpenDiskTree(pszSBNFilename := input_pszSBNFilename; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:402](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L402)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f530265a350a0308"></a>
## `SBNSearchDiskTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSBN` | `const SBNSearchHandle` | Parameter of the source C declaration. |
| `padfBoundsMin` | `const double *` | Parameter of the source C declaration. |
| `padfBoundsMax` | `const double *` | Parameter of the source C declaration. |
| `pnShapeCount` | `int *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTree ( const SBNSearchHandle hSBN , const double * padfBoundsMin , const double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:408](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_791a9652eb0b7669"></a>
## `SBNSearchDiskTreeInteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSBN` | `const SBNSearchHandle` | Parameter of the source C declaration. |
| `bMinX` | `int` | Parameter of the source C declaration. |
| `bMinY` | `int` | Parameter of the source C declaration. |
| `bMaxX` | `int` | Parameter of the source C declaration. |
| `bMaxY` | `int` | Parameter of the source C declaration. |
| `pnShapeCount` | `int *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL1 ( * ) SBNSearchDiskTreeInteger ( const SBNSearchHandle hSBN , int bMinX , int bMinY , int bMaxX , int bMaxY , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:413](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L413)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fbd910666f5636af"></a>
## `SBNSearchFreeIds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `panShapeId` | `int *` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SBNSearchFreeIds ( int * panShapeId )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SBNSearchFreeIds(panShapeId := input_panShapeId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:417](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L417)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37a064636768b6f6"></a>
## `SHPCheckBoundsOverlap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const double *` | Parameter of the source C declaration. |
| `arg2` | `const double *` | Parameter of the source C declaration. |
| `arg3` | `const double *` | Parameter of the source C declaration. |
| `arg4` | `const double *` | Parameter of the source C declaration. |
| `arg5` | `int` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL SHPCheckBoundsOverlap ( const double * , const double * , const double * , const double * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\SHPCheckBoundsOverlap(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:374](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L374)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68ee366bec06b40a"></a>
## `SHPClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPClose(hSHP := input_hSHP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:316](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L316) · [shprewind.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f4de9ef3c1ecd4a"></a>
## `SHPCloseDiskTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDiskTree` | `SHPTreeDiskHandle` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SHPCloseDiskTree ( SHPTreeDiskHandle hDiskTree )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SHPCloseDiskTree(hDiskTree := input_hDiskTree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:386](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L386)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2ed158928c6df30"></a>
## `SHPComputeExtents`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psObject` | `SHPObject *` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SHPComputeExtents ( SHPObject * psObject )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SHPComputeExtents(psObject := input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:304](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L304)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11a4e0339e3e6710"></a>
## `SHPCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszShapeFile` | `const char *` | Parameter of the source C declaration. |
| `nShapeType` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPCreate(pszShapeFile := input_pszShapeFile; nShapeType := input_nShapeType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:292](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L292) · [shprewind.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7eeca180b22e557a"></a>
## `SHPCreateLL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszShapeFile` | `const char *` | Parameter of the source C declaration. |
| `nShapeType` | `int` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
SHPHandle SHPAPI_CALL SHPCreateLL ( const char * pszShapeFile , int nShapeType , const SAHooks * psHooks )
```

**Native result:** `SHPHandle`.

**Call shape:**

```lm2
geo\shapelib\SHPCreateLL(pszShapeFile := input_pszShapeFile; nShapeType := input_nShapeType; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:293](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3659026b8636f48"></a>
## `SHPCreateObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Parameter of the source C declaration. |
| `nShapeId` | `int` | Parameter of the source C declaration. |
| `nParts` | `int` | Parameter of the source C declaration. |
| `panPartStart` | `const int *` | Parameter of the source C declaration. |
| `panPartType` | `const int *` | Parameter of the source C declaration. |
| `nVertices` | `int` | Parameter of the source C declaration. |
| `padfX` | `const double *` | Parameter of the source C declaration. |
| `padfY` | `const double *` | Parameter of the source C declaration. |
| `padfZ` | `const double *` | Parameter of the source C declaration. |
| `padfM` | `const double *` | Parameter of the source C declaration. |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateObject ( int nSHPType , int nShapeId , int nParts , const int * panPartStart , const int * panPartType , int nVertices , const double * padfX , const double * padfY , const double * padfZ , const double * padfM )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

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

Source: [shapefil.h:306](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L306) · [shpadd.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpadd.c#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0566945f89c56218"></a>
## `SHPCreateSimpleObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Parameter of the source C declaration. |
| `nVertices` | `int` | Parameter of the source C declaration. |
| `padfX` | `const double *` | Parameter of the source C declaration. |
| `padfY` | `const double *` | Parameter of the source C declaration. |
| `padfZ` | `const double *` | Parameter of the source C declaration. |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPCreateSimpleObject ( int nSHPType , int nVertices , const double * padfX , const double * padfY , const double * padfZ )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:311](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L311)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31ecc794d54302bf"></a>
## `SHPCreateTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Parameter of the source C declaration. |
| `nDimension` | `int` | Parameter of the source C declaration. |
| `nMaxDepth` | `int` | Parameter of the source C declaration. |
| `padfBoundsMin` | `const double *` | Parameter of the source C declaration. |
| `padfBoundsMax` | `const double *` | Parameter of the source C declaration. |

```c
SHPTree SHPAPI_CALL1 ( * ) SHPCreateTree ( SHPHandle hSHP , int nDimension , int nMaxDepth , const double * padfBoundsMin , const double * padfBoundsMax )
```

**Native result:** `SHPTree SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:361](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L361)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a08f69b99bbac8d"></a>
## `SHPDestroyObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `psObject` | `SHPObject *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPDestroyObject(psObject := input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:303](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L303) · [shprewind.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b182e810949179a"></a>
## `SHPDestroyTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hTree` | `SHPTree *` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SHPDestroyTree ( SHPTree * hTree )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SHPDestroyTree(hTree := input_hTree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:363](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b7c26a8f172ed1b"></a>
## `SHPGetInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `const SHPHandle` | Parameter of the source C declaration. |
| `pnEntities` | `int *` | Parameter of the source C declaration. |
| `pnShapeType` | `int *` | Parameter of the source C declaration. |
| `padfMinBound` | `double *` | Parameter of the source C declaration. |
| `padfMaxBound` | `double *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPGetInfo(hSHP := input_hSHP; pnEntities := input_pnEntities; pnShapeType := input_pnShapeType; padfMinBound := input_padfMinBound; padfMaxBound := input_padfMaxBound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:295](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L295) · [shprewind.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b18d30bf83dba872"></a>
## `SHPOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszShapeFile` | `const char *` | Parameter of the source C declaration. |
| `pszAccess` | `const char *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPOpen(pszShapeFile := input_pszShapeFile; pszAccess := input_pszAccess)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:272](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L272) · [shapefil.h:273](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L273) · [shprewind.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L35)


<a id="method-capi_8a06921562df298b"></a>
## `SHPOpenDiskTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszQIXFilename` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree ( const char * pszQIXFilename , const SAHooks * psHooks )
```

**Native result:** `SHPTreeDiskHandle`.

**Call shape:**

```lm2
geo\shapelib\SHPOpenDiskTree(pszQIXFilename := input_pszQIXFilename; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:383](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L383)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8937de5c81c6209b"></a>
## `SHPOpenLL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszShapeFile` | `const char *` | Parameter of the source C declaration. |
| `pszAccess` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
SHPHandle SHPAPI_CALL SHPOpenLL ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `SHPHandle`.

**Call shape:**

```lm2
geo\shapelib\SHPOpenLL(pszShapeFile := input_pszShapeFile; pszAccess := input_pszAccess; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:275](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L275)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8c58646909f7a763"></a>
## `SHPOpenLLEx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszShapeFile` | `const char *` | Parameter of the source C declaration. |
| `pszAccess` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |
| `bRestoreSHX` | `int` | Parameter of the source C declaration. |

```c
SHPHandle SHPAPI_CALL SHPOpenLLEx ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks , int bRestoreSHX )
```

**Native result:** `SHPHandle`.

**Call shape:**

```lm2
geo\shapelib\SHPOpenLLEx(pszShapeFile := input_pszShapeFile; pszAccess := input_pszAccess; psHooks := input_psHooks; bRestoreSHX := input_bRestoreSHX)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:278](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_991d29616347106a"></a>
## `SHPPartTypeName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nPartType` | `int` | Parameter of the source C declaration. |

```c
const char SHPAPI_CALL1 ( * ) SHPPartTypeName ( int nPartType )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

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

Source: [shapefil.h:320](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L320) · [shpdump.c:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2fe98898c5771bee"></a>
## `SHPReadObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `const SHPHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |

```c
SHPObject SHPAPI_CALL1 ( * ) SHPReadObject ( const SHPHandle hSHP , int iShape )
```

**Native result:** `SHPObject SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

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

Source: [shapefil.h:299](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L299) · [shprewind.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55725f896c611139"></a>
## `SHPRestoreSHX`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pszShapeFile` | `const char *` | Parameter of the source C declaration. |
| `pszAccess` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL SHPRestoreSHX ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\SHPRestoreSHX(pszShapeFile := input_pszShapeFile; pszAccess := input_pszAccess; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:282](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_25914c3275f012fe"></a>
## `SHPRewindObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `const SHPHandle` | Parameter of the source C declaration. |
| `psObject` | `SHPObject *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPRewindObject(hSHP := input_hSHP; psObject := input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:314](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L314) · [shprewind.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0a5bf44ffab8850"></a>
## `SHPSearchDiskTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `padfBoundsMin` | `double *` | Parameter of the source C declaration. |
| `padfBoundsMax` | `double *` | Parameter of the source C declaration. |
| `pnShapeCount` | `int *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTree ( FILE * fp , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:378](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L378)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e152f7c09b5ebbe"></a>
## `SHPSearchDiskTreeEx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hDiskTree` | `const SHPTreeDiskHandle` | Parameter of the source C declaration. |
| `padfBoundsMin` | `double *` | Parameter of the source C declaration. |
| `padfBoundsMax` | `double *` | Parameter of the source C declaration. |
| `pnShapeCount` | `int *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL1 ( * ) SHPSearchDiskTreeEx ( const SHPTreeDiskHandle hDiskTree , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:389](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L389)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0282fee59cb9890"></a>
## `SHPSetFastModeReadObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Parameter of the source C declaration. |
| `bFastMode` | `int` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SHPSetFastModeReadObject ( SHPHandle hSHP , int bFastMode )
```

type. It is illegal to free at hand any of the pointer members of the SHPObject structure

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SHPSetFastModeReadObject(hSHP := input_hSHP; bFastMode := input_bFastMode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shpopen.c:941](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shpopen.c#L941) · [shapefil.h:289](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L289) · [shapefil.h:290](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L290)


<a id="method-capi_5f7510919ab37825"></a>
## `SHPTreeAddShapeId`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hTree` | `SHPTree *` | Parameter of the source C declaration. |
| `psObject` | `SHPObject *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL SHPTreeAddShapeId ( SHPTree * hTree , SHPObject * psObject )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\SHPTreeAddShapeId(hTree := input_hTree; psObject := input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:367](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L367)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d3c56df7173035f8"></a>
## `SHPTreeFindLikelyShapes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hTree` | `const SHPTree *` | Parameter of the source C declaration. |
| `padfBoundsMin` | `double *` | Parameter of the source C declaration. |
| `padfBoundsMax` | `double *` | Parameter of the source C declaration. |
| `arg4` | `int *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL1 ( * ) SHPTreeFindLikelyShapes ( const SHPTree * hTree , double * padfBoundsMin , double * padfBoundsMax , int * )
```

**Native result:** `int SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

Source: [shapefil.h:372](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85395151d9e10ae6"></a>
## `SHPTreeTrimExtraNodes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hTree` | `SHPTree *` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SHPTreeTrimExtraNodes ( SHPTree * hTree )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SHPTreeTrimExtraNodes(hTree := input_hTree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:369](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_613f2e10d654faa4"></a>
## `SHPTypeName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nSHPType` | `int` | Parameter of the source C declaration. |

```c
const char SHPAPI_CALL1 ( * ) SHPTypeName ( int nSHPType )
```

**Native result:** `const char SHPAPI_CALL1 ( * )`.

**Call form:** the extracted source declaration is unresolved; result: parenthesized declarator has no target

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

Source: [shapefil.h:319](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L319) · [shpdump.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shpdump.c#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f7d8482a9651d68"></a>
## `SHPWriteHeader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Parameter of the source C declaration. |

```c
void SHPAPI_CALL SHPWriteHeader ( SHPHandle hSHP )
```

**Native result:** `void`.

**Call shape:**

```lm2
geo\shapelib\SHPWriteHeader(hSHP := input_hSHP)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:317](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L317)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_230f57fb958e9660"></a>
## `SHPWriteObject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hSHP` | `SHPHandle` | Parameter of the source C declaration. |
| `iShape` | `int` | Parameter of the source C declaration. |
| `psObject` | `const SHPObject *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\shapelib\SHPWriteObject(hSHP := input_hSHP; iShape := input_iShape; psObject := input_psObject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:300](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L300) · [shprewind.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/shapelib/shprewind.c#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f9b22497cf685ed"></a>
## `SHPWriteTree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hTree` | `SHPTree *` | Parameter of the source C declaration. |
| `pszFilename` | `const char *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL SHPWriteTree ( SHPTree * hTree , const char * pszFilename )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\SHPWriteTree(hTree := input_hTree; pszFilename := input_pszFilename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:365](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L365)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_82676b43bf6f6f65"></a>
## `SHPWriteTreeLL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hTree` | `SHPTree *` | Parameter of the source C declaration. |
| `pszFilename` | `const char *` | Parameter of the source C declaration. |
| `psHooks` | `const SAHooks *` | Parameter of the source C declaration. |

```c
int SHPAPI_CALL SHPWriteTreeLL ( SHPTree * hTree , const char * pszFilename , const SAHooks * psHooks )
```

**Native result:** `int`.

**Call shape:**

```lm2
geo\shapelib\SHPWriteTreeLL(hTree := input_hTree; pszFilename := input_pszFilename; psHooks := input_psHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [shapefil.h:393](https://github.com/OSGeo/shapelib/blob/d9052c867616295d1bdf1b8a413fedd03a8a9ee0/shapefil.h#L393)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
