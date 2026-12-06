# knowledge_extra:libxls — method reference

Pinned source version: `1.6.4`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_f91225f3e3679465"></a>
## `codepage_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Convert BIFF5 string or compressed BIFF8 string to the encoding desired by the workbook. Returns a NUL-terminated string

**Native result:** `char *`.

**Call shape:**

```lm2
document\sheet\libxls\codepage_decode(s := input_s; len := input_len; pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L325) · [xlstool.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42)


<a id="method-capi_4d6e3214891075f1"></a>
## `get_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `is2` | `BYTE` | Parameter of the source C declaration. |
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )
```

Read and decode string

**Native result:** `char *`.

**Call shape:**

```lm2
document\sheet\libxls\get_string(s := input_s; len := input_len; is2 := input_is2; pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L391) · [xlstool.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45)


<a id="method-capi_01b131cd2962fa7a"></a>
## `transcode_utf16_to_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
char * transcode_utf16_to_utf8 ( const char * s , size_t len )
```

Convert unicode string to UTF-8

**Native result:** `char *`.

**Call shape:**

```lm2
document\sheet\libxls\transcode_utf16_to_utf8(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L352) · [xlstool.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44)


<a id="method-capi_be2c6a85a71d6ef9"></a>
## `unicode_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Convert unicode string to the encoding desired by the workbook

**Native result:** `char *`.

**Call shape:**

```lm2
document\sheet\libxls\unicode_decode(s := input_s; len := input_len; pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.c:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L360) · [xlstool.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43)


<a id="method-capi_7c4fafdf5f185b00"></a>
## `verbose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `char *` | Parameter of the source C declaration. |

```c
void verbose ( char * str )
```

Display string if in debug mode

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\verbose(str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L140) · [xlstool.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40)


<a id="method-capi_98e5bc973eafaddd"></a>
## `xls`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `debug` | `int` | Parameter of the source C declaration. |

```c
int xls ( int debug )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\sheet\libxls\xls(debug := input_debug)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f58092a9bb2c740"></a>
## `xls_cell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Parameter of the source C declaration. |
| `cellRow` | `WORD` | Parameter of the source C declaration. |
| `cellCol` | `WORD` | Parameter of the source C declaration. |

```c
xlsCell * xls_cell ( xlsWorkSheet * pWS , WORD cellRow , WORD cellCol )
```

**Native result:** `xlsCell *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_cell(pWS := input_pWS; cellRow := input_cellRow; cellCol := input_cellCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d67d553341954d94"></a>
## `xls_close_WB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
void xls_close_WB ( xlsWorkBook * pWB )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_close_WB(pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1821ddb66162cc4a"></a>
## `xls_close_WS`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Parameter of the source C declaration. |

```c
void xls_close_WS ( xlsWorkSheet * pWS )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_close_WS(pWS := input_pWS)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bea9aa3ea4ae67f0"></a>
## `xls_close_summaryInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pSI` | `xlsSummaryInfo *` | Parameter of the source C declaration. |

```c
void xls_close_summaryInfo ( xlsSummaryInfo * pSI )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_close_summaryInfo(pSI := input_pSI)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d84bf9d1ce5965e3"></a>
## `xls_getCSS`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
char * xls_getCSS ( xlsWorkBook * pWB )
```

**Native result:** `char *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_getCSS(pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae34785fdcd44863"></a>
## `xls_getColor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `color` | `const WORD` | Parameter of the source C declaration. |
| `def` | `WORD` | Parameter of the source C declaration. |

```c
DWORD xls_getColor ( const WORD color , WORD def )
```

**Native result:** `DWORD`.

**Call shape:**

```lm2
document\sheet\libxls\xls_getColor(color := input_color; def := input_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cacd2a0f64e557d"></a>
## `xls_getError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `code` | `xls_error_t` | Parameter of the source C declaration. |

```c
const char * xls_getError ( xls_error_t code )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_getError(code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_30011475b41714eb"></a>
## `xls_getVersion`

### Arguments

No arguments.

```c
const char * xls_getVersion ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_getVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xls.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebc55cf8cb3dc39b"></a>
## `xls_getWorkSheet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |
| `num` | `int` | Parameter of the source C declaration. |

```c
xlsWorkSheet * xls_getWorkSheet ( xlsWorkBook * pWB , int num )
```

**Native result:** `xlsWorkSheet *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_getWorkSheet(pWB := input_pWB; num := input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cfd47a35de98340"></a>
## `xls_getfcell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |
| `cell` | `struct st_cell_data *` | Parameter of the source C declaration. |
| `label` | `BYTE *` | Parameter of the source C declaration. |

```c
char * xls_getfcell ( xlsWorkBook * pWB , struct st_cell_data * cell , BYTE * label )
```

**Native result:** `char *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_getfcell(pWB := input_pWB; cell := input_cell; label := input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_522df0bb30c79432"></a>
## `xls_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `const char *` | Parameter of the source C declaration. |
| `charset` | `const char *` | Parameter of the source C declaration. |

```c
xlsWorkBook * xls_open ( const char * file , const char * charset )
```

Historical API

**Native result:** `xlsWorkBook *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_open(file := input_file; charset := input_charset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L82) · [xls.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83)


<a id="method-capi_fd9de24b3fa4b246"></a>
## `xls_open_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `data_len` | `size_t` | Parameter of the source C declaration. |
| `charset` | `const char *` | Parameter of the source C declaration. |
| `outError` | `xls_error_t *` | Parameter of the source C declaration. |

```c
xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )
```

**Native result:** `xlsWorkBook *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_open_buffer(data := input_data; data_len := input_data_len; charset := input_charset; outError := input_outError)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c3173d4f986fb965"></a>
## `xls_open_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `const char *` | Parameter of the source C declaration. |
| `charset` | `const char *` | Parameter of the source C declaration. |
| `outError` | `xls_error_t *` | Parameter of the source C declaration. |

```c
xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )
```

Preferred API charset - convert 16bit strings within the spread sheet to this 8-bit encoding (UTF-8 default)

**Native result:** `xlsWorkBook *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_open_file(file := input_file; charset := input_charset; outError := input_outError)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L75) · [xls.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77)


<a id="method-capi_cb8934b986ec8584"></a>
## `xls_parseWorkBook`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
xls_error_t xls_parseWorkBook ( xlsWorkBook * pWB )
```

**Native result:** `xls_error_t`.

**Call shape:**

```lm2
document\sheet\libxls\xls_parseWorkBook(pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dc46c6009dda7cf"></a>
## `xls_parseWorkSheet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Parameter of the source C declaration. |

```c
xls_error_t xls_parseWorkSheet ( xlsWorkSheet * pWS )
```

**Native result:** `xls_error_t`.

**Call shape:**

```lm2
document\sheet\libxls\xls_parseWorkSheet(pWS := input_pWS)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57b635c37b2d674b"></a>
## `xls_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Parameter of the source C declaration. |
| `cellRow` | `WORD` | Parameter of the source C declaration. |

```c
xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )
```

utility function

**Native result:** `xlsRow *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_row(pWS := input_pWS; cellRow := input_cellRow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L92) · [xls.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93)


<a id="method-capi_4a03f59f5356a653"></a>
## `xls_set_formula_hander`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handler` | `xls_formula_handler` | Parameter of the source C declaration. |

```c
void xls_set_formula_hander ( xls_formula_handler handler )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_set_formula_hander(handler := input_handler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a0df3afbdacee4a"></a>
## `xls_showBOF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bof` | `BOF *` | Parameter of the source C declaration. |

```c
void xls_showBOF ( BOF * bof )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showBOF(bof := input_bof)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b918a3a435f86934"></a>
## `xls_showBookInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
void xls_showBookInfo ( xlsWorkBook * pWB )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showBookInfo(pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7c4829f272a522e"></a>
## `xls_showCell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cell` | `struct st_cell_data *` | Parameter of the source C declaration. |

```c
void xls_showCell ( struct st_cell_data * cell )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showCell(cell := input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51680f100faddefa"></a>
## `xls_showColinfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `col` | `struct st_colinfo_data *` | Parameter of the source C declaration. |

```c
void xls_showColinfo ( struct st_colinfo_data * col )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showColinfo(col := input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_350c63804c7d8663"></a>
## `xls_showFont`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `struct st_font_data *` | Parameter of the source C declaration. |

```c
void xls_showFont ( struct st_font_data * font )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showFont(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_61d28ee1b1af92fa"></a>
## `xls_showFormat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `format` | `struct st_format_data *` | Parameter of the source C declaration. |

```c
void xls_showFormat ( struct st_format_data * format )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showFormat(format := input_format)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1c61a26b91b3cbd"></a>
## `xls_showROW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `row` | `struct st_row_data *` | Parameter of the source C declaration. |

```c
void xls_showROW ( struct st_row_data * row )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showROW(row := input_row)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dedeebe76c3fb80a"></a>
## `xls_showXF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `xf` | `XF8 *` | Parameter of the source C declaration. |

```c
void xls_showXF ( XF8 * xf )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\sheet\libxls\xls_showXF(xf := input_xf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xlstool.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_530214781561285b"></a>
## `xls_summaryInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Parameter of the source C declaration. |

```c
xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )
```

http://poi.apache.org/hpsf/internals.html or google "DocumentSummaryInformation and UserDefined Property Sets" and look for MSDN hits

**Native result:** `xlsSummaryInfo *`.

**Call shape:**

```lm2
document\sheet\libxls\xls_summaryInfo(pWB := input_pWB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xls.c:1757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xls.c#L1757) · [xls.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89)
