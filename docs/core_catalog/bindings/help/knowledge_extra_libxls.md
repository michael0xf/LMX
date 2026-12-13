# knowledge_extra:libxls — method reference

Pinned source version: `1.6.4`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `xls_getColor`

Read an XLS cell colour at palette index 8, using 0 as the fallback.

```lm2
PaletteColour:
    return: document\sheet\libxls\DWORD
    run:
        const: document\sheet\libxls\WORD: index := 8
        document\sheet\libxls\WORD: fallback := 0
        return: document\sheet\libxls\xls_getColor(index fallback)
```

In the standard palette index 8 denotes black, with red, green and blue all zero.

[`xls_getColor`](#method-capi_ae34785fdcd44863)

## Practical examples

- [Read cells from a legacy XLS workbook](#scenario-more_data_xls_cells)

## Function examples

[`xls_getVersion`](#worked-capi_30011475b41714eb)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_f91225f3e3679465"></a>
## `codepage_decode`

Convert BIFF5 string or compressed BIFF8 string to the encoding desired by the workbook. Returns a NUL-terminated string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Encoded source string bytes to convert to the requested output encoding. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

**Native result:** `char *`.

**Call shape [`codepage_decode`](../document.lm2#L105219):**

```lm2
document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
```

**C implementation:** [xlstool.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-327)

Source: [xlstool.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-325) · [xlstool.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-42) · [LMX adapter: document.lm2:105207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_4d6e3214891075f1"></a>
## `get_string`

Read and decode string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | BIFF string record beginning with its encoded length and format fields. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |
| `is2` | `BYTE` | Nonzero selects a two-byte string-length field; zero selects a one-byte length field. † |
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )
```

**Native result:** `char *`.

**Call shape [`get_string`](../document.lm2#L105202):**

```lm2
document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
```

**C implementation:** [xlstool.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-392)

Source: [xlstool.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-391) · [xlstool.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-45) · [LMX adapter: document.lm2:105189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105189)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_01b131cd2962fa7a"></a>
## `transcode_utf16_to_utf8`

Convert unicode string to UTF-8

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Encoded source string bytes to convert to the requested output encoding. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |

**LMX result type:** `@char`.

```c
char * transcode_utf16_to_utf8 ( const char * s , size_t len )
```

**Native result:** `char *`.

**Call shape [`transcode_utf16_to_utf8`](../document.lm2#L105184):**

```lm2
document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
```

**C implementation:** [xlstool.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-353)

Source: [xlstool.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-352) · [xlstool.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-44) · [LMX adapter: document.lm2:105176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105176)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_be2c6a85a71d6ef9"></a>
## `unicode_decode`

Convert unicode string to the encoding desired by the workbook

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Encoded source string bytes to convert to the requested output encoding. † |
| `len` | `size_t` | Number of accessible source bytes, including any string header consumed by get_string. † |
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@char`.

```c
char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

**Native result:** `char *`.

**Call shape [`unicode_decode`](../document.lm2#L105228):**

```lm2
document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
```

**C implementation:** [xlstool.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-361)

Source: [xlstool.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-360) · [xlstool.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-43) · [LMX adapter: document.lm2:105207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_7c4fafdf5f185b00"></a>
## `verbose`

Display string if in debug mode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |

```c
void verbose ( char * str )
```

**Native result:** `void`.

**Call shape [`verbose`](../document.lm2#L105336):**

```lm2
document\sheet\libxls\verbose(input_str)
```

**C implementation:** [xlstool.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-141)

Source: [xlstool.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-140) · [xlstool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-40) · [LMX adapter: document.lm2:105331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105331)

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

**Call shape [`xls`](../document.lm2#L105144):**

```lm2
document\sheet\libxls\xls(input_debug)
```

**C implementation:** [xls.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-121)

Source: [xls.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-69) · [LMX adapter: document.lm2:105139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105139)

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

**Call shape [`xls_cell`](../document.lm2#L105299):**

```lm2
document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
```

**C implementation:** [xls.c:1616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1616)

Source: [xls.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-94) · [LMX adapter: document.lm2:105290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105290)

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

**Call shape [`xls_close_WB`](../document.lm2#L105423):**

```lm2
document\sheet\libxls\xls_close_WB(input_pWB)
```

**C implementation:** [xls.c:1629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1629)

Source: [xls.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-80) · [LMX adapter: document.lm2:105418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105418)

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

**Call shape [`xls_close_WS`](../document.lm2#L105448):**

```lm2
document\sheet\libxls\xls_close_WS(input_pWS)
```

**C implementation:** [xls.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1708)

Source: [xls.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-87) · [LMX adapter: document.lm2:105444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105444)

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

**Call shape [`xls_close_summaryInfo`](../document.lm2#L105391):**

```lm2
document\sheet\libxls\xls_close_summaryInfo(input_pSI)
```

**C implementation:** [xls.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1775)

Source: [xls.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-90) · [LMX adapter: document.lm2:105386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105386)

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

**Call shape [`xls_getCSS`](../document.lm2#L105402):**

```lm2
document\sheet\libxls\xls_getCSS(input_pWB)
```

**C implementation:** [xlstool.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-737)

Source: [xlstool.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-56) · [LMX adapter: document.lm2:105396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_ae34785fdcd44863"></a>
## `xls_getColor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `color` | `const: WORD` | Workbook palette color index to resolve. † |
| `def` | `WORD` | Default palette index used when the requested index is outside the ordinary palette. † |

**LMX result type:** `DWORD`.

```c
DWORD xls_getColor ( const WORD color , WORD def )
```

**Native result:** `DWORD`.

**Call shape [`xls_getColor`](../document.lm2#L105156):**

```lm2
document\sheet\libxls\xls_getColor(input_color input_def)
```

**C implementation:** [xlstool.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-465)

Source: [xlstool.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-46) · [LMX adapter: document.lm2:105149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_2cacd2a0f64e557d"></a>
## `xls_getError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `xls_error_t` | Library error code whose readable explanation is requested. † |

**LMX result type:** `const: @char`.

```c
const char * xls_getError ( xls_error_t code )
```

**Native result:** `const char *`.

**Call shape [`xls_getError`](../document.lm2#L105577):**

```lm2
document\sheet\libxls\xls_getError(input_code)
```

**C implementation:** [xls.c:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1738)

Source: [xls.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-67) · [LMX adapter: document.lm2:105572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105572)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_30011475b41714eb"></a>
## `xls_getVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * xls_getVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`xls_getVersion`](../document.lm2#L105308):**

```lm2
document\sheet\libxls\xls_getVersion()
```

<a id="worked-capi_30011475b41714eb"></a>
**LMX example · `xls_getVersion`**

Save the address returned by `xls_getVersion` and check it before accessing the data.

```lm2
const: @char: address := document\sheet\libxls\xls_getVersion()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [xls.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1733)

Source: [xls.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-66) · [LMX adapter: document.lm2:105303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105303)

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

**Call shape [`xls_getWorkSheet`](../document.lm2#L105257):**

```lm2
document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
```

**C implementation:** [xls.c:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1445)

Source: [xls.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-86) · [LMX adapter: document.lm2:105249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105249)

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

**Call shape [`xls_getfcell`](../document.lm2#L105272):**

```lm2
document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
```

**C implementation:** [xlstool.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-650)

Source: [xlstool.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-55) · [LMX adapter: document.lm2:105262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105262)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_522df0bb30c79432"></a>
## `xls_open`

Historical API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const: @char` | Path of the binary XLS workbook to open. † |
| `charset` | `const: @char` | Requested output character encoding for decoded workbook strings, normally UTF-8. † |

**LMX result type:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open ( const char * file , const char * charset )
```

**Native result:** `xlsWorkBook *`.

**Call shape [`xls_open`](../document.lm2#L105134):**

```lm2
document\sheet\libxls\xls_open(input_file input_charset)
```

**C implementation:** [xls.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1574)

Source: [xls.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-82) · [LMX adapter: document.lm2:105126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105126) · [xls.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-83) · [LMX adapter: document.lm2:105126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105126)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_fd9de24b3fa4b246"></a>
## `xls_open_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @uchar` | In-memory bytes of the binary XLS workbook to open. † |
| `data_len` | `size_t` | Length or extent of the data referenced by `data`. † |
| `charset` | `const: @char` | Requested output character encoding for decoded workbook strings, normally UTF-8. † |
| `outError` | `@xls_error_t` | Optional destination for the workbook-opening error code. † |

**LMX result type:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )
```

**Native result:** `xlsWorkBook *`.

**Call shape [`xls_open_buffer`](../document.lm2#L105244):**

```lm2
document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
```

**C implementation:** [xls.c:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1592)

Source: [xls.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-78) · [LMX adapter: document.lm2:105233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105233)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)

<a id="scenario-more_data_xls_cells"></a>
**Read cells from a legacy XLS workbook**

Open a small embedded XLS from the library’s retained test fixtures and parse its first worksheet. Row and column numbers passed to xls_cell start at zero.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_libxls.lm2"
include: "fixtures/more_data_xls_cells.lm3"

XlsCells:
    return: int
    run:
        document\sheet\libxls\xls_error_t: error := XlsNative\LIBXLS_OK()
        @document\sheet\libxls\xlsWorkBook: book := document\sheet\xls_open_buffer(@XlsCellsFixture\bytes[0], 35840, "UTF-8", @error)
        Standard\assert(book != 0 && error = XlsNative\LIBXLS_OK() && book\sheets\count > 0)
        @document\sheet\libxls\xlsWorkSheet: worksheet := document\sheet\xls_getWorkSheet(book, 0)
        Standard\assert(worksheet != 0 && document\sheet\xls_parseWorkSheet(worksheet) = XlsNative\LIBXLS_OK())
        @document\sheet\libxls\xlsCell: first := document\sheet\xls_cell(worksheet, 0, 0)
        @document\sheet\libxls\xlsCell: eighth := document\sheet\xls_cell(worksheet, 0, 7)
        Standard\assert(first != 0 && first\str != 0 && Standard\strcmp(first\str, "a") = 0)
        Standard\assert(eighth != 0 && eighth\str != 0 && Standard\strcmp(eighth\str, "h") = 0)
        document\sheet\xls_close_WS(worksheet)
        document\sheet\xls_close_WB(book)
        Standard\puts("XLS cells: A1=a, H1=h")
        return: 0
```

Check a in A1 and h in H1. Cell pointers belong to the worksheet: finish reading them before closing the worksheet and workbook.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.lm3&lang=en&ref=main#line-1)


<a id="method-capi_c3173d4f986fb965"></a>
## `xls_open_file`

Preferred API charset - convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const: @char` | Path of the binary XLS workbook to open. † |
| `charset` | `const: @char` | convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default) |
| `outError` | `@xls_error_t` | Optional destination for the workbook-opening error code. † |

**LMX result type:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )
```

**Native result:** `xlsWorkBook *`.

**Call shape [`xls_open_file`](../document.lm2#L105171):**

```lm2
document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
```

**C implementation:** [xls.c:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1579)

Source: [xls.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-75) · [LMX adapter: document.lm2:105161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105161) · [xls.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-77) · [LMX adapter: document.lm2:105161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105161) · [xls.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-76) · [LMX adapter: document.lm2:105161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105161)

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

**Call shape [`xls_parseWorkBook`](../document.lm2#L105439):**

```lm2
document\sheet\libxls\xls_parseWorkBook(input_pWB)
```

**C implementation:** [xls.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-863)

Source: [xls.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-72) · [LMX adapter: document.lm2:105433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105433)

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

**Call shape [`xls_parseWorkSheet`](../document.lm2#L105457):**

```lm2
document\sheet\libxls\xls_parseWorkSheet(input_pWS)
```

**C implementation:** [xls.c:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1268)

Source: [xls.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-73) · [LMX adapter: document.lm2:105452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105452)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_57b635c37b2d674b"></a>
## `xls_row`

utility function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Worksheet state containing row, column and cell records linked to its workbook. † |
| `cellRow` | `WORD` | Zero-based worksheet row index. † |

**LMX result type:** `@xlsRow`.

```c
xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )
```

**Native result:** `xlsRow *`.

**Call shape [`xls_row`](../document.lm2#L105285):**

```lm2
document\sheet\libxls\xls_row(input_pWS input_cellRow)
```

**C implementation:** [xls.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1605)

Source: [xls.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-92) · [LMX adapter: document.lm2:105277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105277) · [xls.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-93) · [LMX adapter: document.lm2:105277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105277)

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

**Call shape [`xls_set_formula_hander`](../document.lm2#L105596):**

```lm2
document\sheet\libxls\xls_set_formula_hander(input_handler)
```

**C implementation:** [xls.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1912)

Source: [xls.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-70) · [LMX adapter: document.lm2:105592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105592)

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

**Call shape [`xls_showBOF`](../document.lm2#L105317):**

```lm2
document\sheet\libxls\xls_showBOF(input_bof)
```

**C implementation:** [xlstool.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-513)

Source: [xlstool.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-57) · [LMX adapter: document.lm2:105313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105313)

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

**Call shape [`xls_showBookInfo`](../document.lm2#L105429):**

```lm2
document\sheet\libxls\xls_showBookInfo(input_pWB)
```

**C implementation:** [xlstool.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-482)

Source: [xlstool.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-48) · [LMX adapter: document.lm2:105418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105418)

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

**Call shape [`xls_showCell`](../document.lm2#L105345):**

```lm2
document\sheet\libxls\xls_showCell(input_cell)
```

**C implementation:** [xlstool.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-581)

Source: [xlstool.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-51) · [LMX adapter: document.lm2:105341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105341)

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

**Call shape [`xls_showColinfo`](../document.lm2#L105354):**

```lm2
document\sheet\libxls\xls_showColinfo(input_col)
```

**C implementation:** [xlstool.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-563)

Source: [xlstool.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-50) · [LMX adapter: document.lm2:105350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105350)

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

**Call shape [`xls_showFont`](../document.lm2#L105363):**

```lm2
document\sheet\libxls\xls_showFont(input_font)
```

**C implementation:** [xlstool.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-599)

Source: [xlstool.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-52) · [LMX adapter: document.lm2:105359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105359)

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

**Call shape [`xls_showFormat`](../document.lm2#L105372):**

```lm2
document\sheet\libxls\xls_showFormat(input_format)
```

**C implementation:** [xlstool.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-627)

Source: [xlstool.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-54) · [LMX adapter: document.lm2:105368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105368)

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

**Call shape [`xls_showROW`](../document.lm2#L105381):**

```lm2
document\sheet\libxls\xls_showROW(input_row)
```

**C implementation:** [xlstool.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-551)

Source: [xlstool.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-49) · [LMX adapter: document.lm2:105377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105377)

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

**Call shape [`xls_showXF`](../document.lm2#L105326):**

```lm2
document\sheet\libxls\xls_showXF(input_xf)
```

**C implementation:** [xlstool.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=en#line-633)

Source: [xlstool.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=en#line-53) · [LMX adapter: document.lm2:105322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105322)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)


<a id="method-capi_530214781561285b"></a>
## `xls_summaryInfo`

http://poi.apache.org/hpsf/internals.html or google "DocumentSummaryInformation and UserDefined Property Sets" and look for MSDN hits

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. † |

**LMX result type:** `@xlsSummaryInfo`.

```c
xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )
```

**Native result:** `xlsSummaryInfo *`.

**Call shape [`xls_summaryInfo`](../document.lm2#L105414):**

```lm2
document\sheet\libxls\xls_summaryInfo(input_pWB)
```

**C implementation:** [xls.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1762)

Source: [xls.c:1757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=en#line-1757) · [xls.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=en#line-89) · [LMX adapter: document.lm2:105406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105406)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Microsoft Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) · [Repository: libxls](https://github.com/libxls/libxls)
