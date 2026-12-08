# knowledge_extra:libxls — method reference

Pinned source version: `1.6.4`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_f91225f3e3679465"></a>
## `codepage_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Encoded source string bytes to convert to the requested output encoding. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Convert BIFF5 string or compressed BIFF8 string to the encoding desired by the workbook. Returns a NUL-terminated string

**Native result:** `char *`.

**Call shape [`codepage_decode`](../document.lm2#L105262):**

```lm2
document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-327)

Source: [xlstool.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L325) · [xlstool.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_4d6e3214891075f1"></a>
## `get_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | BIFF string record beginning with its encoded length and format fields. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |
| `is2` | `BYTE` | Nonzero selects a two-byte string-length field; zero selects a one-byte length field. † |
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )
```

Read and decode string

**Native result:** `char *`.

**Call shape [`get_string`](../document.lm2#L105246):**

```lm2
document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-392)

Source: [xlstool.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L391) · [xlstool.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_01b131cd2962fa7a"></a>
## `transcode_utf16_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Encoded source string bytes to convert to the requested output encoding. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |

**LMX result type:** `@char`.

```c
char * transcode_utf16_to_utf8 ( const char * s , size_t len )
```

Convert unicode string to UTF-8

**Native result:** `char *`.

**Call shape [`transcode_utf16_to_utf8`](../document.lm2#L105229):**

```lm2
document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-353)

Source: [xlstool.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L352) · [xlstool.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_be2c6a85a71d6ef9"></a>
## `unicode_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Encoded source string bytes to convert to the requested output encoding. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Convert unicode string to the encoding desired by the workbook

**Native result:** `char *`.

**Call shape [`unicode_decode`](../document.lm2#L105270):**

```lm2
document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-361)

Source: [xlstool.c:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L360) · [xlstool.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_7c4fafdf5f185b00"></a>
## `verbose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |

```c
void verbose ( char * str )
```

Display string if in debug mode

**Native result:** `void`.

**Call shape [`verbose`](../document.lm2#L105376):**

```lm2
document\sheet\libxls\verbose(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-141)

Source: [xlstool.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L140) · [xlstool.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_98e5bc973eafaddd"></a>
## `xls`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `debug` | `int` | Diagnostic verbosity level assigned to the library's debug output. † |

**LMX result type:** `int`.

```c
int xls ( int debug )
```

**Native result:** `int`.

**Call shape [`xls`](../document.lm2#L105189):**

```lm2
document\sheet\libxls\xls(input_debug)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-121)

Source: [xls.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_1f58092a9bb2c740"></a>
## `xls_cell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Worksheet state containing row, column and cell records linked to its workbook. † |
| `cellRow` | `WORD` | Zero-based worksheet row index. † |
| `cellCol` | `WORD` | Zero-based worksheet column index. † |

**LMX result type:** `@xlsCell`.

```c
xlsCell * xls_cell ( xlsWorkSheet * pWS , WORD cellRow , WORD cellCol )
```

**Native result:** `xlsCell *`.

**Call shape [`xls_cell`](../document.lm2#L105339):**

```lm2
document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1616)

Source: [xls.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_d67d553341954d94"></a>
## `xls_close_WB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

```c
void xls_close_WB ( xlsWorkBook * pWB )
```

**Native result:** `void`.

**Call shape [`xls_close_WB`](../document.lm2#L105459):**

```lm2
document\sheet\libxls\xls_close_WB(input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1629)

Source: [xls.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_1821ddb66162cc4a"></a>
## `xls_close_WS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Worksheet state containing row, column and cell records linked to its workbook. † |

```c
void xls_close_WS ( xlsWorkSheet * pWS )
```

**Native result:** `void`.

**Call shape [`xls_close_WS`](../document.lm2#L105482):**

```lm2
document\sheet\libxls\xls_close_WS(input_pWS)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1708)

Source: [xls.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_bea9aa3ea4ae67f0"></a>
## `xls_close_summaryInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSI` | `@xlsSummaryInfo` | Loaded document summary properties, including author, title and related metadata, to release. † |

```c
void xls_close_summaryInfo ( xlsSummaryInfo * pSI )
```

**Native result:** `void`.

**Call shape [`xls_close_summaryInfo`](../document.lm2#L105430):**

```lm2
document\sheet\libxls\xls_close_summaryInfo(input_pSI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1775)

Source: [xls.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_d84bf9d1ce5965e3"></a>
## `xls_getCSS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * xls_getCSS ( xlsWorkBook * pWB )
```

**Native result:** `char *`.

**Call shape [`xls_getCSS`](../document.lm2#L105440):**

```lm2
document\sheet\libxls\xls_getCSS(input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-737)

Source: [xlstool.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_ae34785fdcd44863"></a>
## `xls_getColor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color` | `const_WORD` | Workbook palette color index to resolve. † |
| `def` | `WORD` | Default palette index used when the requested index is outside the ordinary palette. † |

**LMX result type:** `DWORD`.

```c
DWORD xls_getColor ( const WORD color , WORD def )
```

**Native result:** `DWORD`.

**Call shape [`xls_getColor`](../document.lm2#L105201):**

```lm2
document\sheet\libxls\xls_getColor(input_color input_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-465)

Source: [xlstool.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_2cacd2a0f64e557d"></a>
## `xls_getError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `xls_error_t` | Library error code whose readable explanation is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * xls_getError ( xls_error_t code )
```

**Native result:** `const char *`.

**Call shape [`xls_getError`](../document.lm2#L105611):**

```lm2
document\sheet\libxls\xls_getError(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1738)

Source: [xls.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_30011475b41714eb"></a>
## `xls_getVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * xls_getVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`xls_getVersion`](../document.lm2#L105348):**

```lm2
document\sheet\libxls\xls_getVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [xls.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1733)

Source: [xls.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_ebc55cf8cb3dc39b"></a>
## `xls_getWorkSheet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |
| `num` | `int` | Zero-based index of the worksheet to open within the workbook. † |

**LMX result type:** `@xlsWorkSheet`.

```c
xlsWorkSheet * xls_getWorkSheet ( xlsWorkBook * pWB , int num )
```

**Native result:** `xlsWorkSheet *`.

**Call shape [`xls_getWorkSheet`](../document.lm2#L105298):**

```lm2
document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1445)

Source: [xls.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_6cfd47a35de98340"></a>
## `xls_getfcell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |
| `cell` | `@struct_st_cell_data` | Parsed cell record carrying the cell kind, numeric value and formatting index. † |
| `label` | `@BYTE` | Encoded BIFF label payload or shared-string index used for string-valued cell records. † |

**LMX result type:** `@char`.

```c
char * xls_getfcell ( xlsWorkBook * pWB , struct st_cell_data * cell , BYTE * label )
```

**Native result:** `char *`.

**Call shape [`xls_getfcell`](../document.lm2#L105312):**

```lm2
document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-650)

Source: [xlstool.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_522df0bb30c79432"></a>
## `xls_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const_char_ptr` | Path of the binary XLS workbook to open. † |
| `charset` | `const_char_ptr` | Requested output character encoding for decoded workbook strings, normally UTF-8. † |

**LMX result type:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open ( const char * file , const char * charset )
```

Historical API

**Native result:** `xlsWorkBook *`.

**Call shape [`xls_open`](../document.lm2#L105179):**

```lm2
document\sheet\libxls\xls_open(input_file input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1574)

Source: [xls.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L82) · [xls.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_fd9de24b3fa4b246"></a>
## `xls_open_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_uchar_ptr` | In-memory bytes of the binary XLS workbook to open. † |
| `data_len` | `size_t` | Length or extent of the data referenced by `data`. † |
| `charset` | `const_char_ptr` | Requested output character encoding for decoded workbook strings, normally UTF-8. † |
| `outError` | `@xls_error_t` | Optional destination for the workbook-opening error code. † |

**LMX result type:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )
```

**Native result:** `xlsWorkBook *`.

**Call shape [`xls_open_buffer`](../document.lm2#L105286):**

```lm2
document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1592)

Source: [xls.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_c3173d4f986fb965"></a>
## `xls_open_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const_char_ptr` | Path of the binary XLS workbook to open. † |
| `charset` | `const_char_ptr` | convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default) |
| `outError` | `@xls_error_t` | Optional destination for the workbook-opening error code. † |

**LMX result type:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )
```

Preferred API charset - convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default)

**Native result:** `xlsWorkBook *`.

**Call shape [`xls_open_file`](../document.lm2#L105216):**

```lm2
document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1579)

Source: [xls.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L75) · [xls.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77) · [xls.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L76)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_cb8934b986ec8584"></a>
## `xls_parseWorkBook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `xls_error_t`.

```c
xls_error_t xls_parseWorkBook ( xlsWorkBook * pWB )
```

**Native result:** `xls_error_t`.

**Call shape [`xls_parseWorkBook`](../document.lm2#L105473):**

```lm2
document\sheet\libxls\xls_parseWorkBook(input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-863)

Source: [xls.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_3dc46c6009dda7cf"></a>
## `xls_parseWorkSheet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Worksheet state containing row, column and cell records linked to its workbook. † |

**LMX result type:** `xls_error_t`.

```c
xls_error_t xls_parseWorkSheet ( xlsWorkSheet * pWS )
```

**Native result:** `xls_error_t`.

**Call shape [`xls_parseWorkSheet`](../document.lm2#L105491):**

```lm2
document\sheet\libxls\xls_parseWorkSheet(input_pWS)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1268)

Source: [xls.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_57b635c37b2d674b"></a>
## `xls_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Worksheet state containing row, column and cell records linked to its workbook. † |
| `cellRow` | `WORD` | Zero-based worksheet row index. † |

**LMX result type:** `@xlsRow`.

```c
xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )
```

utility function

**Native result:** `xlsRow *`.

**Call shape [`xls_row`](../document.lm2#L105325):**

```lm2
document\sheet\libxls\xls_row(input_pWS input_cellRow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1605)

Source: [xls.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L92) · [xls.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_4a03f59f5356a653"></a>
## `xls_set_formula_hander`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handler` | `xls_formula_handler` | Application callback receiving formula records during worksheet parsing. † |

```c
void xls_set_formula_hander ( xls_formula_handler handler )
```

**Native result:** `void`.

**Call shape [`xls_set_formula_hander`](../document.lm2#L105630):**

```lm2
document\sheet\libxls\xls_set_formula_hander(input_handler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1912)

Source: [xls.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_8a0df3afbdacee4a"></a>
## `xls_showBOF`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bof` | `@BOF` | BIFF record header whose identifier and payload size are printed. † |

```c
void xls_showBOF ( BOF * bof )
```

**Native result:** `void`.

**Call shape [`xls_showBOF`](../document.lm2#L105357):**

```lm2
document\sheet\libxls\xls_showBOF(input_bof)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-513)

Source: [xlstool.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_b918a3a435f86934"></a>
## `xls_showBookInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

```c
void xls_showBookInfo ( xlsWorkBook * pWB )
```

**Native result:** `void`.

**Call shape [`xls_showBookInfo`](../document.lm2#L105464):**

```lm2
document\sheet\libxls\xls_showBookInfo(input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-482)

Source: [xlstool.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_c7c4829f272a522e"></a>
## `xls_showCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@struct_st_cell_data` | Parsed cell record whose coordinates, value and format information are printed. † |

```c
void xls_showCell ( struct st_cell_data * cell )
```

**Native result:** `void`.

**Call shape [`xls_showCell`](../document.lm2#L105385):**

```lm2
document\sheet\libxls\xls_showCell(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-581)

Source: [xlstool.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_51680f100faddefa"></a>
## `xls_showColinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `col` | `@struct_st_colinfo_data` | Column-format record whose span, width and formatting information are printed. † |

```c
void xls_showColinfo ( struct st_colinfo_data * col )
```

**Native result:** `void`.

**Call shape [`xls_showColinfo`](../document.lm2#L105394):**

```lm2
document\sheet\libxls\xls_showColinfo(input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-563)

Source: [xlstool.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_350c63804c7d8663"></a>
## `xls_showFont`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@struct_st_font_data` | Workbook font record whose name and appearance attributes are printed. † |

```c
void xls_showFont ( struct st_font_data * font )
```

**Native result:** `void`.

**Call shape [`xls_showFont`](../document.lm2#L105403):**

```lm2
document\sheet\libxls\xls_showFont(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-599)

Source: [xlstool.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_61d28ee1b1af92fa"></a>
## `xls_showFormat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `@struct_st_format_data` | Number-format record whose identifier and format string are printed. † |

```c
void xls_showFormat ( struct st_format_data * format )
```

**Native result:** `void`.

**Call shape [`xls_showFormat`](../document.lm2#L105412):**

```lm2
document\sheet\libxls\xls_showFormat(input_format)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-627)

Source: [xlstool.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_b1c61a26b91b3cbd"></a>
## `xls_showROW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `row` | `@struct_st_row_data` | Worksheet row record whose bounds and row attributes are printed. † |

```c
void xls_showROW ( struct st_row_data * row )
```

**Native result:** `void`.

**Call shape [`xls_showROW`](../document.lm2#L105421):**

```lm2
document\sheet\libxls\xls_showROW(input_row)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-551)

Source: [xlstool.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_dedeebe76c3fb80a"></a>
## `xls_showXF`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xf` | `@XF8` | BIFF extended-format record containing font, number-format and cell-style attributes to print. † |

```c
void xls_showXF ( XF8 * xf )
```

**Native result:** `void`.

**Call shape [`xls_showXF`](../document.lm2#L105366):**

```lm2
document\sheet\libxls\xls_showXF(input_xf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlstool.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-633)

Source: [xlstool.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_530214781561285b"></a>
## `xls_summaryInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@xlsSummaryInfo`.

```c
xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )
```

http://poi.apache.org/hpsf/internals.html or google "DocumentSummaryInformation and UserDefined Property Sets" and look for MSDN hits

**Native result:** `xlsSummaryInfo *`.

**Call shape [`xls_summaryInfo`](../document.lm2#L105451):**

```lm2
document\sheet\libxls\xls_summaryInfo(input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xls.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1762)

Source: [xls.c:1757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xls.c#L1757) · [xls.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)
