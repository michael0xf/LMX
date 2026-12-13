# pdf_extra:pdfio — method reference

Pinned source version: `1.6.6`. License: Apache-2.0 with optional exceptions; embedded MD5 Zlib-style and SHA-256 BSD-3-Clause notices; CC0-1.0 ICC data.

<a id="example"></a>
## LMX example · `pdfioArrayGetSize`

Create an array in an open PDF and append 1 and 2 with `pdfioArrayAppendNumber`. Find the number of readable elements.

```lm2
PdfArraySize:
    @document\pdf\pdfio\pdfio_array_t: numbers
    return: size_t
    run:
        return: document\pdf\pdfio\pdfioArrayGetSize(numbers)
```

The size is 2. The last element has zero-based index 1.

[`pdfioArrayGetSize`](#method-capi_98004f45defe6c26)

## Practical examples

- [Save a PDF and read its metadata](#scenario-more_data_pdfio_metadata)

## Function examples

[`pdfioContentSave`](#worked-capi_4f83d7353c43eb0f) · [`pdfioContentStroke`](#worked-capi_67d88a5d3f4d66eb) · [`pdfioDictGetNumPairs`](#worked-capi_2a874837a6573db7) · [`pdfioImageGetBytesPerLine`](#worked-capi_663a1ea8da87e7af)

[`pdfioObjGetLength`](#worked-capi_b90ea813a21b7f01) · [`pdfioStreamClose`](#worked-capi_b25329a67df41f71) · [`ttfGetNumFonts`](#worked-capi_2dc6f4ffcce21db2) · [`ttfGetVersion`](#worked-capi_fe09e61d9d12d481)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_1b3155b96ef3418e"></a>
## `pdfioArrayAppendArray`

Functions...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `@pdfio_array_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendArray`](../document.lm2#L102106):**

```lm2
document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
```

**C implementation:** [pdfio-array.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-25)

Source: [pdfio.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-128) · [LMX adapter: document.lm2:102098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102098) · [pdfio.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-132) · [LMX adapter: document.lm2:102098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102098) · [pdfio-array.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-26) · [pdfio-array.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-27)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:132 (pdfio: pdfioArrayAppendArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-132) · [LMX adapter: document.lm2:102098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102098)


<a id="method-capi_a3a65ca1df58d5a9"></a>
## `pdfioArrayAppendBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `const: @uchar` | [in] Value |
| `valuelen` | `size_t` | [in] Length of value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendBinary`](../document.lm2#L100212):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
```

**C implementation:** [pdfio-array.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-49)

Source: [pdfio.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-133) · [LMX adapter: document.lm2:100203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100203) · [pdfio-array.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-50) · [pdfio-array.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-51) · [pdfio-array.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:133 (pdfio: pdfioArrayAppendBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-133) · [LMX adapter: document.lm2:100203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100203)


<a id="method-capi_f12ec090c48c204c"></a>
## `pdfioArrayAppendBoolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `native_bool` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendBoolean ( pdfio_array_t * a , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendBoolean`](../document.lm2#L100236):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
```

**C implementation:** [pdfio-array.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-87)

Source: [pdfio.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-134) · [LMX adapter: document.lm2:100229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100229) · [pdfio-array.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-88) · [pdfio-array.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:134 (pdfio: pdfioArrayAppendBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-134) · [LMX adapter: document.lm2:100229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100229)


<a id="method-capi_49584214d88253d8"></a>
## `pdfioArrayAppendDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `time_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendDate ( pdfio_array_t * a , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendDate`](../document.lm2#L100387):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
```

**C implementation:** [pdfio-array.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-111)

Source: [pdfio.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-135) · [LMX adapter: document.lm2:100380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100380) · [pdfio-array.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-112) · [pdfio-array.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:135 (pdfio: pdfioArrayAppendDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-135) · [LMX adapter: document.lm2:100380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100380)


<a id="method-capi_e09a975179ac17a8"></a>
## `pdfioArrayAppendDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `@pdfio_dict_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendDict ( pdfio_array_t * a , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendDict`](../document.lm2#L100248):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
```

**C implementation:** [pdfio-array.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-135)

Source: [pdfio.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-136) · [LMX adapter: document.lm2:100241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100241) · [pdfio-array.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-136) · [pdfio-array.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-137)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:136 (pdfio: pdfioArrayAppendDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-136) · [LMX adapter: document.lm2:100241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100241)


<a id="method-capi_13175d3256cdc4bb"></a>
## `pdfioArrayAppendName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `const: @char` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendName`](../document.lm2#L100192):**

```lm2
document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
```

**C implementation:** [pdfio-array.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-159)

Source: [pdfio.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-137) · [LMX adapter: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100185) · [pdfio-array.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-160) · [pdfio-array.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:137 (pdfio: pdfioArrayAppendName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-137) · [LMX adapter: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100185)


<a id="method-capi_e52d5a6fcb4db201"></a>
## `pdfioArrayAppendNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `double` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendNumber ( pdfio_array_t * a , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendNumber`](../document.lm2#L100224):**

```lm2
document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
```

**C implementation:** [pdfio-array.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-183)

Source: [pdfio.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-138) · [LMX adapter: document.lm2:100217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100217) · [pdfio-array.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-184) · [pdfio-array.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:138 (pdfio: pdfioArrayAppendNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-138) · [LMX adapter: document.lm2:100217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100217)


<a id="method-capi_0659fad67cedef73"></a>
## `pdfioArrayAppendObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `@pdfio_obj_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendObj ( pdfio_array_t * a , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendObj`](../document.lm2#L100260):**

```lm2
document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
```

**C implementation:** [pdfio-array.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-207)

Source: [pdfio.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-139) · [LMX adapter: document.lm2:100253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100253) · [pdfio-array.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-208) · [pdfio-array.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:139 (pdfio: pdfioArrayAppendObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-139) · [LMX adapter: document.lm2:100253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100253)


<a id="method-capi_d88155222432ef01"></a>
## `pdfioArrayAppendString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `const: @char` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendString`](../document.lm2#L100198):**

```lm2
document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
```

**C implementation:** [pdfio-array.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-232)

Source: [pdfio.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-140) · [LMX adapter: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100185) · [pdfio-array.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-233) · [pdfio-array.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:140 (pdfio: pdfioArrayAppendString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-140) · [LMX adapter: document.lm2:100185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100185)


<a id="method-capi_9b6df76da86683ba"></a>
## `pdfioArrayCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `a` | `@pdfio_array_t` | [in] Original array |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCopy ( pdfio_file_t * pdf , pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCopy`](../document.lm2#L100956):**

```lm2
document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
```

**C implementation:** [pdfio-array.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-256)

Source: [pdfio.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-141) · [LMX adapter: document.lm2:100949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100949) · [pdfio-array.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-257) · [pdfio-array.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-256)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:141 (pdfio: pdfioArrayCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-141) · [LMX adapter: document.lm2:100949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100949)


<a id="method-capi_0a9d87dfcc2ecb2b"></a>
## `pdfioArrayCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreate`](../document.lm2#L102184):**

```lm2
document\pdf\pdfio\pdfioArrayCreate(input_pdf)
```

**C implementation:** [pdfio-array.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-301)

Source: [pdfio.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-142) · [LMX adapter: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102179)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:142 (pdfio: pdfioArrayCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-142) · [LMX adapter: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102179)


<a id="method-capi_6a19a7e1fd01e939"></a>
## `pdfioArrayCreateColorFromICCObj`

Functions...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `icc_object` | `@pdfio_obj_t` | [in] ICC profile object |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromICCObj`](../document.lm2#L101027):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
```

<details>
<summary>Details from the library documentation</summary>

Color array functions...

</details>

**C implementation:** [pdfio-content.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-200)

Source: [pdfio-content.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-60) · [LMX adapter: document.lm2:101019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101019) · [pdfio-content.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-65) · [LMX adapter: document.lm2:101019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101019) · [pdfio-content.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-202) · [pdfio-content.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:65 (pdfio: pdfioArrayCreateColorFromICCObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-65) · [LMX adapter: document.lm2:101019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101019)


<a id="method-capi_0cc06e5fcf141931"></a>
## `pdfioArrayCreateColorFromMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `num_colors` | `size_t` | [in] Number of colors (1 or 3) |
| `gamma` | `double` | [in] Gamma value |
| `matrix` | `const: @[][3]double` | [in] XYZ transform |
| `white_point` | `const: @[]double` | [in] White point |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromMatrix`](../document.lm2#L101110):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
```

**C implementation:** [pdfio-content.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-227)

Source: [pdfio-content.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-66) · [LMX adapter: document.lm2:101097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101097) · [pdfio-content.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-230) · [pdfio-content.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-231) · [pdfio-content.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-229) · [pdfio-content.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-228) · [pdfio-content.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:66 (pdfio: pdfioArrayCreateColorFromMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-66) · [LMX adapter: document.lm2:101097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101097)


<a id="method-capi_d8c292ef14facb46"></a>
## `pdfioArrayCreateColorFromPalette`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `num_colors` | `size_t` | [in] Number of colors |
| `colors` | `const: @uchar` | [in] RGB values for colors |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromPalette`](../document.lm2#L101092):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
```

**C implementation:** [pdfio-content.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-313)

Source: [pdfio-content.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-67) · [LMX adapter: document.lm2:101083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101083) · [pdfio-content.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-316) · [pdfio-content.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-315) · [pdfio-content.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:67 (pdfio: pdfioArrayCreateColorFromPalette)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-67) · [LMX adapter: document.lm2:101083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101083)


<a id="method-capi_c0d0ef9dd3498f50"></a>
## `pdfioArrayCreateColorFromPrimaries`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `num_colors` | `size_t` | [in] Number of colors (1 or 3) |
| `gamma` | `double` | [in] Gama value |
| `wx` | `double` | [in] White point X chromacity |
| `wy` | `double` | [in] White point Y chromacity |
| `rx` | `double` | [in] Red X chromacity |
| `ry` | `double` | [in] Red Y chromacity |
| `gx` | `double` | [in] Green X chromacity |
| `gy` | `double` | [in] Green Y chromacity |
| `bx` | `double` | [in] Blue X chromacity |
| `by` | `double` | [in] Blue Y chromacity |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPrimaries ( pdfio_file_t * pdf , size_t num_colors , double gamma , double wx , double wy , double rx , double ry , double gx , double gy , double bx , double by ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromPrimaries`](../document.lm2#L101140):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
```

**C implementation:** [pdfio-content.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-343)

Source: [pdfio-content.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-68) · [LMX adapter: document.lm2:101115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101115) · [pdfio-content.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-353) · [pdfio-content.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-354) · [pdfio-content.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-346) · [pdfio-content.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-351) · [pdfio-content.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-352) · [pdfio-content.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-345) · [pdfio-content.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-344) · [pdfio-content.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-349) · [pdfio-content.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-350) · [pdfio-content.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-347) · [pdfio-content.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-348)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:68 (pdfio: pdfioArrayCreateColorFromPrimaries)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-68) · [LMX adapter: document.lm2:101115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101115)


<a id="method-capi_b18764a8e7aae02e"></a>
## `pdfioArrayCreateColorFromStandard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `num_colors` | `size_t` | [in] Number of colors (1, 3, or 4) |
| `cs` | `pdfio_cs_t` | [in] Color space enumeration |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromStandard ( pdfio_file_t * pdf , size_t num_colors , pdfio_cs_t cs )
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromStandard`](../document.lm2#L101154):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
```

**C implementation:** [pdfio-content.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-419)

Source: [pdfio-content.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-69) · [LMX adapter: document.lm2:101145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101145) · [pdfio-content.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-422) · [pdfio-content.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-421) · [pdfio-content.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:69 (pdfio: pdfioArrayCreateColorFromStandard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-69) · [LMX adapter: document.lm2:101145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101145)


<a id="method-capi_ed3b6f95970ba498"></a>
## `pdfioArrayGetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayGetArray ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayGetArray`](../document.lm2#L100272):**

```lm2
document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
```

**C implementation:** [pdfio-array.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

Source: [pdfio.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-143) · [LMX adapter: document.lm2:100265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100265) · [pdfio-array.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406) · [pdfio-array.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-407)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:143 (pdfio: pdfioArrayGetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-143) · [LMX adapter: document.lm2:100265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100265)


<a id="method-capi_d4c001a8b27eb874"></a>
## `pdfioArrayGetBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |
| `length` | `@size_t` | [out] Length of string |

**LMX result type:** `@uchar`.

```c
extern unsigned char * pdfioArrayGetBinary ( pdfio_array_t * a , size_t n , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Call shape [`pdfioArrayGetBinary`](../document.lm2#L100375):**

```lm2
document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
```

**C implementation:** [pdfio-array.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-421)

Source: [pdfio.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-144) · [LMX adapter: document.lm2:100366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100366) · [pdfio-array.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-422) · [pdfio-array.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-424) · [pdfio-array.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-423)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:144 (pdfio: pdfioArrayGetBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-144) · [LMX adapter: document.lm2:100366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100366)


<a id="method-capi_855bfcc9408afd67"></a>
## `pdfioArrayGetBoolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayGetBoolean ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayGetBoolean`](../document.lm2#L100311):**

```lm2
document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
```

**C implementation:** [pdfio-array.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

Source: [pdfio.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-145) · [LMX adapter: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100304) · [pdfio-array.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455) · [pdfio-array.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-456)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:145 (pdfio: pdfioArrayGetBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-145) · [LMX adapter: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100304)


<a id="method-capi_ba3175cdd74c1cd2"></a>
## `pdfioArrayGetDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `time_t`.

```c
extern time_t pdfioArrayGetDate ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape [`pdfioArrayGetDate`](../document.lm2#L100361):**

```lm2
document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
```

**C implementation:** [pdfio-array.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

Source: [pdfio.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-146) · [LMX adapter: document.lm2:100354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100354) · [pdfio-array.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470) · [pdfio-array.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-471)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:146 (pdfio: pdfioArrayGetDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-146) · [LMX adapter: document.lm2:100354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100354)


<a id="method-capi_0013afe182a653e5"></a>
## `pdfioArrayGetDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioArrayGetDict ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioArrayGetDict`](../document.lm2#L100339):**

```lm2
document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
```

**C implementation:** [pdfio-array.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

Source: [pdfio.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-147) · [LMX adapter: document.lm2:100332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100332) · [pdfio-array.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485) · [pdfio-array.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-486)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:147 (pdfio: pdfioArrayGetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-147) · [LMX adapter: document.lm2:100332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100332)


<a id="method-capi_b42190da4c35685d"></a>
## `pdfioArrayGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioArrayGetName`](../document.lm2#L100283):**

```lm2
document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
```

**C implementation:** [pdfio-array.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

Source: [pdfio.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-148) · [LMX adapter: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100276) · [pdfio-array.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500) · [pdfio-array.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-501)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:148 (pdfio: pdfioArrayGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-148) · [LMX adapter: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100276)


<a id="method-capi_644109ee9227e8f5"></a>
## `pdfioArrayGetNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `double`.

```c
extern double pdfioArrayGetNumber ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioArrayGetNumber`](../document.lm2#L100300):**

```lm2
document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
```

**C implementation:** [pdfio-array.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

Source: [pdfio.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-149) · [LMX adapter: document.lm2:100293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100293) · [pdfio-array.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515) · [pdfio-array.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:149 (pdfio: pdfioArrayGetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-149) · [LMX adapter: document.lm2:100293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100293)


<a id="method-capi_5a377cfc177162a5"></a>
## `pdfioArrayGetObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioArrayGetObj ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioArrayGetObj`](../document.lm2#L100350):**

```lm2
document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
```

**C implementation:** [pdfio-array.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

Source: [pdfio.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-150) · [LMX adapter: document.lm2:100343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100343) · [pdfio-array.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530) · [pdfio-array.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-531)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:150 (pdfio: pdfioArrayGetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-150) · [LMX adapter: document.lm2:100343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100343)


<a id="method-capi_98004f45defe6c26"></a>
## `pdfioArrayGetSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | PDF array whose number of stored values is requested. † |

**LMX result type:** `size_t`.

```c
extern size_t pdfioArrayGetSize ( pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioArrayGetSize`](../document.lm2#L102094):**

```lm2
document\pdf\pdfio\pdfioArrayGetSize(input_a)
```

**C implementation:** [pdfio-array.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-545)

Source: [pdfio.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-151) · [LMX adapter: document.lm2:102089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102089)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:151 (pdfio: pdfioArrayGetSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-151) · [LMX adapter: document.lm2:102089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102089)


<a id="method-capi_ad8f8df992374a2f"></a>
## `pdfioArrayGetString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioArrayGetString`](../document.lm2#L100289):**

```lm2
document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
```

**C implementation:** [pdfio-array.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

Source: [pdfio.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-152) · [LMX adapter: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100276) · [pdfio-array.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580) · [pdfio-array.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-581)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:152 (pdfio: pdfioArrayGetString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-152) · [LMX adapter: document.lm2:100276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100276)


<a id="method-capi_1a762650a2955b6b"></a>
## `pdfioArrayGetType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `pdfio_valtype_t`.

```c
extern pdfio_valtype_t pdfioArrayGetType ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Call shape [`pdfioArrayGetType`](../document.lm2#L100328):**

```lm2
document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
```

**C implementation:** [pdfio-array.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

Source: [pdfio.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-153) · [LMX adapter: document.lm2:100321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100321) · [pdfio-array.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595) · [pdfio-array.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-596)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:153 (pdfio: pdfioArrayGetType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-153) · [LMX adapter: document.lm2:100321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100321)


<a id="method-capi_8d8fa98a07dbc8d8"></a>
## `pdfioArrayRemove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayRemove ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayRemove`](../document.lm2#L100317):**

```lm2
document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
```

**C implementation:** [pdfio-array.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

Source: [pdfio.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-154) · [LMX adapter: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100304) · [pdfio-array.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675) · [pdfio-array.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-676)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:154 (pdfio: pdfioArrayRemove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-154) · [LMX adapter: document.lm2:100304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100304)


<a id="method-capi_fe05d65dab9bdebe"></a>
## `pdfioContentBeginMarked`

PDF content drawing functions...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `tag` | `const: @char` | [in] Tag name of marked content |
| `dict` | `@pdfio_dict_t` | [in] Dictionary of parameters or `NULL` if none |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentBeginMarked`](../document.lm2#L101301):**

```lm2
document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
```

**C implementation:** [pdfio-content.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-484)

Source: [pdfio-content.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-71) · [LMX adapter: document.lm2:101291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101291) · [pdfio-content.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-72) · [LMX adapter: document.lm2:101291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101291) · [pdfio-content.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-487) · [pdfio-content.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-485) · [pdfio-content.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-486)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:72 (pdfio: pdfioContentBeginMarked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-72) · [LMX adapter: document.lm2:101291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101291)


<a id="method-capi_736ccbbdc5748892"></a>
## `pdfioContentClip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `even_odd` | `native_bool` | [in] Even/odd fill vs. non-zero winding rule |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentClip ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentClip`](../document.lm2#L101697):**

```lm2
document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
```

**C implementation:** [pdfio-content.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-529)

Source: [pdfio-content.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-73) · [LMX adapter: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101690) · [pdfio-content.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-531) · [pdfio-content.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-530)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:73 (pdfio: pdfioContentClip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-73) · [LMX adapter: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101690)


<a id="method-capi_f804db2d77f5232a"></a>
## `pdfioContentDrawImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const: @char` | [in] Image name |
| `x` | `double` | [in] X offset of image |
| `y` | `double` | [in] Y offset of image |
| `w` | `double` | [in] Width of image |
| `h` | `double` | [in] Height of image |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentDrawImage`](../document.lm2#L101286):**

```lm2
document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
```

**C implementation:** [pdfio-content.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-545)

Source: [pdfio-content.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-74) · [LMX adapter: document.lm2:101271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101271) · [pdfio-content.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-551) · [pdfio-content.c:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-547) · [pdfio-content.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-546) · [pdfio-content.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-550) · [pdfio-content.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-548) · [pdfio-content.c:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:74 (pdfio: pdfioContentDrawImage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-74) · [LMX adapter: document.lm2:101271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101271)


<a id="method-capi_2931cb3a9b38fa9b"></a>
## `pdfioContentEndMarked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentEndMarked ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentEndMarked`](../document.lm2#L102340):**

```lm2
document\pdf\pdfio\pdfioContentEndMarked(input_st)
```

**C implementation:** [pdfio-content.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-567)

Source: [pdfio-content.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-75) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335) · [pdfio-content.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-568)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:75 (pdfio: pdfioContentEndMarked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-75) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_62290b2cd4956539"></a>
## `pdfioContentFill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `even_odd` | `native_bool` | [in] Even/odd fill vs. non-zero winding rule |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentFill ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentFill`](../document.lm2#L101703):**

```lm2
document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
```

**C implementation:** [pdfio-content.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-579)

Source: [pdfio-content.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-76) · [LMX adapter: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101690) · [pdfio-content.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-581) · [pdfio-content.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-580)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:76 (pdfio: pdfioContentFill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-76) · [LMX adapter: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101690)


<a id="method-capi_8a825eddf831991a"></a>
## `pdfioContentFillAndStroke`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `even_odd` | `native_bool` | [in] Even/odd fill vs. non-zero winding |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentFillAndStroke ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentFillAndStroke`](../document.lm2#L101709):**

```lm2
document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
```

**C implementation:** [pdfio-content.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-592)

Source: [pdfio-content.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-77) · [LMX adapter: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101690) · [pdfio-content.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-594) · [pdfio-content.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-593)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:77 (pdfio: pdfioContentFillAndStroke)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-77) · [LMX adapter: document.lm2:101690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101690)


<a id="method-capi_e76f9d4d5575d852"></a>
## `pdfioContentMatrixConcat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `m` | `pdfio_matrix_t` | [in] Transform matrix |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentMatrixConcat ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentMatrixConcat`](../document.lm2#L101777):**

```lm2
document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
```

**C implementation:** [pdfio-content.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-606)

Source: [pdfio-content.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-78) · [LMX adapter: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101770) · [pdfio-content.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-608) · [pdfio-content.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-607)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:78 (pdfio: pdfioContentMatrixConcat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-78) · [LMX adapter: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101770)


<a id="method-capi_2403ecd85f2ab93d"></a>
## `pdfioContentMatrixRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `degrees` | `double` | [in] Rotation angle in degrees counter-clockwise |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentMatrixRotate ( pdfio_stream_t * st , double degrees ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentMatrixRotate`](../document.lm2#L101327):**

```lm2
document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
```

**C implementation:** [pdfio-content.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-619)

Source: [pdfio-content.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-79) · [LMX adapter: document.lm2:101320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101320) · [pdfio-content.c:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-621) · [pdfio-content.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-620)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:79 (pdfio: pdfioContentMatrixRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-79) · [LMX adapter: document.lm2:101320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101320)


<a id="method-capi_a35cc59cd2011c96"></a>
## `pdfioContentMatrixScale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `sx` | `double` | [in] X scale |
| `sy` | `double` | [in] Y scale |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentMatrixScale ( pdfio_stream_t * st , double sx , double sy ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentMatrixScale`](../document.lm2#L101453):**

```lm2
document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
```

**C implementation:** [pdfio-content.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-638)

Source: [pdfio-content.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-80) · [LMX adapter: document.lm2:101444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101444) · [pdfio-content.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-639) · [pdfio-content.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-640) · [pdfio-content.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:80 (pdfio: pdfioContentMatrixScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-80) · [LMX adapter: document.lm2:101444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101444)


<a id="method-capi_f3e2895601f52d91"></a>
## `pdfioContentMatrixTranslate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `tx` | `double` | [in] X offset |
| `ty` | `double` | [in] Y offset |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentMatrixTranslate ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentMatrixTranslate`](../document.lm2#L101466):**

```lm2
document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
```

**C implementation:** [pdfio-content.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-652)

Source: [pdfio-content.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-81) · [LMX adapter: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101457) · [pdfio-content.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-653) · [pdfio-content.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-654) · [pdfio-content.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-655)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:81 (pdfio: pdfioContentMatrixTranslate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-81) · [LMX adapter: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101457)


<a id="method-capi_2b074edc7cba1d7b"></a>
## `pdfioContentPathClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathClose`](../document.lm2#L102345):**

```lm2
document\pdf\pdfio\pdfioContentPathClose(input_st)
```

**C implementation:** [pdfio-content.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-666)

Source: [pdfio-content.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-82) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335) · [pdfio-content.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-667)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:82 (pdfio: pdfioContentPathClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-82) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_2400790a543ab6c5"></a>
## `pdfioContentPathCurve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `x1` | `double` | [in] X position 1 |
| `y1` | `double` | [in] Y position 1 |
| `x2` | `double` | [in] X position 2 |
| `y2` | `double` | [in] Y position 2 |
| `x3` | `double` | [in] X position 3 |
| `y3` | `double` | [in] Y position 3 |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathCurve ( pdfio_stream_t * st , double x1 , double y1 , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathCurve`](../document.lm2#L101655):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
```

**C implementation:** [pdfio-content.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-678)

Source: [pdfio-content.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-83) · [LMX adapter: document.lm2:101638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101638) · [pdfio-content.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-679) · [pdfio-content.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-680) · [pdfio-content.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-682) · [pdfio-content.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-684) · [pdfio-content.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-681) · [pdfio-content.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-683) · [pdfio-content.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:83 (pdfio: pdfioContentPathCurve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-83) · [LMX adapter: document.lm2:101638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101638)


<a id="method-capi_05c139fa17f813f9"></a>
## `pdfioContentPathCurve13`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `x1` | `double` | [in] X position 1 |
| `y1` | `double` | [in] Y position 1 |
| `x3` | `double` | [in] X position 3 |
| `y3` | `double` | [in] Y position 3 |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathCurve13 ( pdfio_stream_t * st , double x1 , double y1 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathCurve13`](../document.lm2#L101599):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
```

**C implementation:** [pdfio-content.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-696)

Source: [pdfio-content.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-84) · [LMX adapter: document.lm2:101586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101586) · [pdfio-content.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-697) · [pdfio-content.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-698) · [pdfio-content.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-700) · [pdfio-content.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-699) · [pdfio-content.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-701)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:84 (pdfio: pdfioContentPathCurve13)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-84) · [LMX adapter: document.lm2:101586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101586)


<a id="method-capi_59db04057fa6c94d"></a>
## `pdfioContentPathCurve23`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `x2` | `double` | [in] X position 2 |
| `y2` | `double` | [in] Y position 2 |
| `x3` | `double` | [in] X position 3 |
| `y3` | `double` | [in] Y position 3 |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathCurve23 ( pdfio_stream_t * st , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathCurve23`](../document.lm2#L101616):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
```

**C implementation:** [pdfio-content.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-712)

Source: [pdfio-content.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-85) · [LMX adapter: document.lm2:101603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101603) · [pdfio-content.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-713) · [pdfio-content.c:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-714) · [pdfio-content.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-716) · [pdfio-content.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-715) · [pdfio-content.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-717)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:85 (pdfio: pdfioContentPathCurve23)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-85) · [LMX adapter: document.lm2:101603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101603)


<a id="method-capi_142547a1f5f81c48"></a>
## `pdfioContentPathEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | Writable PDF content stream receiving drawing or text operators and their operands. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathEnd`](../document.lm2#L102350):**

```lm2
document\pdf\pdfio\pdfioContentPathEnd(input_st)
```

**C implementation:** [pdfio-content.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-730)

Source: [pdfio-content.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-86) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:86 (pdfio: pdfioContentPathEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-86) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_6dc1da7d167950b7"></a>
## `pdfioContentPathLineTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `x` | `double` | [in] X position |
| `y` | `double` | [in] Y position |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathLineTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathLineTo`](../document.lm2#L101493):**

```lm2
document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
```

**C implementation:** [pdfio-content.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-741)

Source: [pdfio-content.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-87) · [LMX adapter: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101484) · [pdfio-content.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-742) · [pdfio-content.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-743) · [pdfio-content.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-744)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:87 (pdfio: pdfioContentPathLineTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-87) · [LMX adapter: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101484)


<a id="method-capi_7151ed5598ab2762"></a>
## `pdfioContentPathMoveTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `x` | `double` | [in] X position |
| `y` | `double` | [in] Y position |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathMoveTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathMoveTo`](../document.lm2#L101500):**

```lm2
document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
```

**C implementation:** [pdfio-content.c:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-755)

Source: [pdfio-content.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-88) · [LMX adapter: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101484) · [pdfio-content.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-756) · [pdfio-content.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-757) · [pdfio-content.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-758)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:88 (pdfio: pdfioContentPathMoveTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-88) · [LMX adapter: document.lm2:101484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101484)


<a id="method-capi_21145a614bd24101"></a>
## `pdfioContentPathRect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `x` | `double` | [in] X offset |
| `y` | `double` | [in] Y offset |
| `width` | `double` | [in] Width |
| `height` | `double` | [in] Height |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentPathRect ( pdfio_stream_t * st , double x , double y , double width , double height ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentPathRect`](../document.lm2#L101633):**

```lm2
document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
```

**C implementation:** [pdfio-content.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-769)

Source: [pdfio-content.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-89) · [LMX adapter: document.lm2:101620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101620) · [pdfio-content.c:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-774) · [pdfio-content.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-770) · [pdfio-content.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-773) · [pdfio-content.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-771) · [pdfio-content.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-772)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:89 (pdfio: pdfioContentPathRect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-89) · [LMX adapter: document.lm2:101620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101620)


<a id="method-capi_b98461d5b6852b6d"></a>
## `pdfioContentRestore`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentRestore ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentRestore`](../document.lm2#L102355):**

```lm2
document\pdf\pdfio\pdfioContentRestore(input_st)
```

**C implementation:** [pdfio-content.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-785)

Source: [pdfio-content.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-90) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335) · [pdfio-content.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:90 (pdfio: pdfioContentRestore)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-90) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_4f83d7353c43eb0f"></a>
## `pdfioContentSave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | Writable PDF content stream receiving drawing or text operators and their operands. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSave ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSave`](../document.lm2#L102360):**

```lm2
document\pdf\pdfio\pdfioContentSave(input_st)
```

<a id="worked-capi_4f83d7353c43eb0f"></a>
**LMX example · `pdfioContentSave`**

Record the answer from `pdfioContentSave` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\pdf\pdfio\pdfioContentSave(st)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [pdfio-content.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-797)

Source: [pdfio-content.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-91) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:91 (pdfio: pdfioContentSave)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-91) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_69971e4747beb8d0"></a>
## `pdfioContentSetDashPattern`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `phase` | `double` | [in] Phase (offset within pattern) |
| `on` | `double` | [in] On length |
| `off` | `double` | [in] Off length |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetDashPattern ( pdfio_stream_t * st , double phase , double on , double off ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetDashPattern`](../document.lm2#L101516):**

```lm2
document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
```

**C implementation:** [pdfio-content.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-811)

Source: [pdfio-content.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-92) · [LMX adapter: document.lm2:101505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101505) · [pdfio-content.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-815) · [pdfio-content.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-814) · [pdfio-content.c:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-813) · [pdfio-content.c:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-812)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:92 (pdfio: pdfioContentSetDashPattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-92) · [LMX adapter: document.lm2:101505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101505)


<a id="method-capi_f23cadd76c510abc"></a>
## `pdfioContentSetFillColorDeviceCMYK`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `c` | `double` | [in] Cyan value (0.0 to 1.0) |
| `m` | `double` | [in] Magenta value (0.0 to 1.0) |
| `y` | `double` | [in] Yellow value (0.0 to 1.0) |
| `k` | `double` | [in] Black value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorDeviceCMYK`](../document.lm2#L101573):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

**C implementation:** [pdfio-content.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-831)

Source: [pdfio-content.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-93) · [LMX adapter: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101560) · [pdfio-content.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-833) · [pdfio-content.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-836) · [pdfio-content.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-834) · [pdfio-content.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-832) · [pdfio-content.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-835)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:93 (pdfio: pdfioContentSetFillColorDeviceCMYK)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-93) · [LMX adapter: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101560)


<a id="method-capi_5c45572c435e16bc"></a>
## `pdfioContentSetFillColorDeviceGray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `g` | `double` | [in] Gray value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorDeviceGray`](../document.lm2#L101349):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
```

**C implementation:** [pdfio-content.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-847)

Source: [pdfio-content.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-94) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342) · [pdfio-content.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-849) · [pdfio-content.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-848)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:94 (pdfio: pdfioContentSetFillColorDeviceGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-94) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342)


<a id="method-capi_0941b04df0008f97"></a>
## `pdfioContentSetFillColorDeviceRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `r` | `double` | [in] Red value (0.0 to 1.0) |
| `g` | `double` | [in] Green value (0.0 to 1.0) |
| `b` | `double` | [in] Blue value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorDeviceRGB`](../document.lm2#L101531):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
```

**C implementation:** [pdfio-content.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-860)

Source: [pdfio-content.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-95) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520) · [pdfio-content.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-864) · [pdfio-content.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-863) · [pdfio-content.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-862) · [pdfio-content.c:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:95 (pdfio: pdfioContentSetFillColorDeviceRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-95) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520)


<a id="method-capi_3617514c1a1f72d2"></a>
## `pdfioContentSetFillColorGray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `g` | `double` | [in] Gray value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorGray`](../document.lm2#L101355):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
```

**C implementation:** [pdfio-content.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-875)

Source: [pdfio-content.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-96) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342) · [pdfio-content.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-877) · [pdfio-content.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-876)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:96 (pdfio: pdfioContentSetFillColorGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-96) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342)


<a id="method-capi_6fa5184ba3e03fa0"></a>
## `pdfioContentSetFillColorRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `r` | `double` | [in] Red value (0.0 to 1.0) |
| `g` | `double` | [in] Green value (0.0 to 1.0) |
| `b` | `double` | [in] Blue value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorRGB`](../document.lm2#L101539):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
```

**C implementation:** [pdfio-content.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-888)

Source: [pdfio-content.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-97) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520) · [pdfio-content.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-892) · [pdfio-content.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-891) · [pdfio-content.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-890) · [pdfio-content.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-889)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:97 (pdfio: pdfioContentSetFillColorRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-97) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520)


<a id="method-capi_14e2a08904d3f6f9"></a>
## `pdfioContentSetFillColorSpace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const: @char` | [in] Color space name |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorSpace`](../document.lm2#L101235):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
```

**C implementation:** [pdfio-content.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-903)

Source: [pdfio-content.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-98) · [LMX adapter: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101228) · [pdfio-content.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-905) · [pdfio-content.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-904)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:98 (pdfio: pdfioContentSetFillColorSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-98) · [LMX adapter: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101228)


<a id="method-capi_717bc506cd33f850"></a>
## `pdfioContentSetFlatness`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `f` | `double` | [in] Flatness value (0.0 to 100.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFlatness ( pdfio_stream_t * st , double f ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFlatness`](../document.lm2#L101338):**

```lm2
document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
```

**C implementation:** [pdfio-content.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-916)

Source: [pdfio-content.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-99) · [LMX adapter: document.lm2:101331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101331) · [pdfio-content.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-918) · [pdfio-content.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:99 (pdfio: pdfioContentSetFlatness)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-99) · [LMX adapter: document.lm2:101331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101331)


<a id="method-capi_a1aa5ddfe4ff2e85"></a>
## `pdfioContentSetLineCap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `lc` | `pdfio_linecap_t` | [in] Line cap value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetLineCap ( pdfio_stream_t * st , pdfio_linecap_t lc ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetLineCap`](../document.lm2#L101753):**

```lm2
document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
```

**C implementation:** [pdfio-content.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-929)

Source: [pdfio-content.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-100) · [LMX adapter: document.lm2:101746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101746) · [pdfio-content.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-931) · [pdfio-content.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-930)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:100 (pdfio: pdfioContentSetLineCap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-100) · [LMX adapter: document.lm2:101746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101746)


<a id="method-capi_71e76462834d4d55"></a>
## `pdfioContentSetLineJoin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `lj` | `pdfio_linejoin_t` | [in] Line join value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetLineJoin ( pdfio_stream_t * st , pdfio_linejoin_t lj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetLineJoin`](../document.lm2#L101765):**

```lm2
document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
```

**C implementation:** [pdfio-content.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-942)

Source: [pdfio-content.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-101) · [LMX adapter: document.lm2:101758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101758) · [pdfio-content.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-944) · [pdfio-content.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-943)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:101 (pdfio: pdfioContentSetLineJoin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-101) · [LMX adapter: document.lm2:101758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101758)


<a id="method-capi_eb2a06a86ad24845"></a>
## `pdfioContentSetLineWidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `width` | `double` | [in] Line width value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetLineWidth ( pdfio_stream_t * st , double width ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetLineWidth`](../document.lm2#L101439):**

```lm2
document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
```

**C implementation:** [pdfio-content.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-955)

Source: [pdfio-content.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-102) · [LMX adapter: document.lm2:101432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101432) · [pdfio-content.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-956) · [pdfio-content.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:102 (pdfio: pdfioContentSetLineWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-102) · [LMX adapter: document.lm2:101432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101432)


<a id="method-capi_6dbd35187854ac98"></a>
## `pdfioContentSetMiterLimit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `limit` | `double` | [in] Miter limit value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetMiterLimit ( pdfio_stream_t * st , double limit ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetMiterLimit`](../document.lm2#L101389):**

```lm2
document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
```

**C implementation:** [pdfio-content.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-968)

Source: [pdfio-content.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-103) · [LMX adapter: document.lm2:101382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101382) · [pdfio-content.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-970) · [pdfio-content.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-969)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:103 (pdfio: pdfioContentSetMiterLimit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-103) · [LMX adapter: document.lm2:101382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101382)


<a id="method-capi_326b2d5f095e7a9d"></a>
## `pdfioContentSetStrokeColorDeviceCMYK`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `c` | `double` | [in] Cyan value (0.0 to 1.0) |
| `m` | `double` | [in] Magenta value (0.0 to 1.0) |
| `y` | `double` | [in] Yellow value (0.0 to 1.0) |
| `k` | `double` | [in] Black value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorDeviceCMYK`](../document.lm2#L101582):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

**C implementation:** [pdfio-content.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-981)

Source: [pdfio-content.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-104) · [LMX adapter: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101560) · [pdfio-content.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-983) · [pdfio-content.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-986) · [pdfio-content.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-984) · [pdfio-content.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-982) · [pdfio-content.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-985)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:104 (pdfio: pdfioContentSetStrokeColorDeviceCMYK)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-104) · [LMX adapter: document.lm2:101560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101560)


<a id="method-capi_8edeff5831e9d58b"></a>
## `pdfioContentSetStrokeColorDeviceGray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `g` | `double` | [in] Gray value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorDeviceGray`](../document.lm2#L101361):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
```

**C implementation:** [pdfio-content.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-997)

Source: [pdfio-content.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-105) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342) · [pdfio-content.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-999) · [pdfio-content.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-998)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:105 (pdfio: pdfioContentSetStrokeColorDeviceGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-105) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342)


<a id="method-capi_453b81892e90f9cf"></a>
## `pdfioContentSetStrokeColorDeviceRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `r` | `double` | [in] Red value (0.0 to 1.0) |
| `g` | `double` | [in] Green value (0.0 to 1.0) |
| `b` | `double` | [in] Blue value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorDeviceRGB`](../document.lm2#L101547):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
```

**C implementation:** [pdfio-content.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1010)

Source: [pdfio-content.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-106) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520) · [pdfio-content.c:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1014) · [pdfio-content.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1013) · [pdfio-content.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1012) · [pdfio-content.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1011)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:106 (pdfio: pdfioContentSetStrokeColorDeviceRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-106) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520)


<a id="method-capi_8e84516cba91447b"></a>
## `pdfioContentSetStrokeColorGray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `g` | `double` | [in] Gray value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorGray`](../document.lm2#L101367):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
```

**C implementation:** [pdfio-content.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1025)

Source: [pdfio-content.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-107) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342) · [pdfio-content.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1027) · [pdfio-content.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1026)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:107 (pdfio: pdfioContentSetStrokeColorGray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-107) · [LMX adapter: document.lm2:101342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101342)


<a id="method-capi_c4ab5b17c9b3613d"></a>
## `pdfioContentSetStrokeColorRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `r` | `double` | [in] Red value (0.0 to 1.0) |
| `g` | `double` | [in] Green value (0.0 to 1.0) |
| `b` | `double` | [in] Blue value (0.0 to 1.0) |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorRGB`](../document.lm2#L101555):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
```

**C implementation:** [pdfio-content.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1038)

Source: [pdfio-content.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-108) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520) · [pdfio-content.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1042) · [pdfio-content.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1041) · [pdfio-content.c:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1040) · [pdfio-content.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1039)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:108 (pdfio: pdfioContentSetStrokeColorRGB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-108) · [LMX adapter: document.lm2:101520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101520)


<a id="method-capi_fe6fac3cc55937cb"></a>
## `pdfioContentSetStrokeColorSpace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const: @char` | [in] Color space name |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorSpace`](../document.lm2#L101241):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
```

**C implementation:** [pdfio-content.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1053)

Source: [pdfio-content.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-109) · [LMX adapter: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101228) · [pdfio-content.c:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1055) · [pdfio-content.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1054)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:109 (pdfio: pdfioContentSetStrokeColorSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-109) · [LMX adapter: document.lm2:101228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101228)


<a id="method-capi_6401884f7c91839b"></a>
## `pdfioContentSetTextCharacterSpacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `spacing` | `double` | [in] Character spacing |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextCharacterSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextCharacterSpacing`](../document.lm2#L101422):**

```lm2
document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
```

**C implementation:** [pdfio-content.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1066)

Source: [pdfio-content.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-110) · [LMX adapter: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101415) · [pdfio-content.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1068) · [pdfio-content.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:110 (pdfio: pdfioContentSetTextCharacterSpacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-110) · [LMX adapter: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101415)


<a id="method-capi_03b7d4f811c0fc36"></a>
## `pdfioContentSetTextFont`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const: @char` | [in] Font name |
| `size` | `double` | [in] Font size |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextFont`](../document.lm2#L101266):**

```lm2
document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
```

**C implementation:** [pdfio-content.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1079)

Source: [pdfio-content.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-111) · [LMX adapter: document.lm2:101257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101257) · [pdfio-content.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1081) · [pdfio-content.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1082) · [pdfio-content.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1080)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:111 (pdfio: pdfioContentSetTextFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-111) · [LMX adapter: document.lm2:101257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101257)


<a id="method-capi_29f7c0baad9d8d47"></a>
## `pdfioContentSetTextLeading`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `leading` | `double` | [in] Leading (line height) value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextLeading ( pdfio_stream_t * st , double leading ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextLeading`](../document.lm2#L101378):**

```lm2
document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
```

**C implementation:** [pdfio-content.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1093)

Source: [pdfio-content.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-112) · [LMX adapter: document.lm2:101371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101371) · [pdfio-content.c:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1095) · [pdfio-content.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1094)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:112 (pdfio: pdfioContentSetTextLeading)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-112) · [LMX adapter: document.lm2:101371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101371)


<a id="method-capi_4da7e77588c4850a"></a>
## `pdfioContentSetTextMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `m` | `pdfio_matrix_t` | [in] Transform matrix |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextMatrix ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextMatrix`](../document.lm2#L101783):**

```lm2
document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
```

**C implementation:** [pdfio-content.c:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1106)

Source: [pdfio-content.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-113) · [LMX adapter: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101770) · [pdfio-content.c:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1108) · [pdfio-content.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1107)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:113 (pdfio: pdfioContentSetTextMatrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-113) · [LMX adapter: document.lm2:101770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101770)


<a id="method-capi_3f51cac8b6bee61d"></a>
## `pdfioContentSetTextRenderingMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `mode` | `pdfio_textrendering_t` | [in] Text rendering mode |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextRenderingMode ( pdfio_stream_t * st , pdfio_textrendering_t mode ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextRenderingMode`](../document.lm2#L101795):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
```

**C implementation:** [pdfio-content.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1119)

Source: [pdfio-content.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-114) · [LMX adapter: document.lm2:101788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101788) · [pdfio-content.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1121) · [pdfio-content.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:114 (pdfio: pdfioContentSetTextRenderingMode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-114) · [LMX adapter: document.lm2:101788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101788)


<a id="method-capi_50dd6ba19cf64f1c"></a>
## `pdfioContentSetTextRise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `rise` | `double` | [in] Y offset |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextRise ( pdfio_stream_t * st , double rise ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextRise`](../document.lm2#L101411):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
```

**C implementation:** [pdfio-content.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1132)

Source: [pdfio-content.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-115) · [LMX adapter: document.lm2:101404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101404) · [pdfio-content.c:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1134) · [pdfio-content.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:115 (pdfio: pdfioContentSetTextRise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-115) · [LMX adapter: document.lm2:101404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101404)


<a id="method-capi_27099eb5337c6964"></a>
## `pdfioContentSetTextWordSpacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `spacing` | `double` | [in] Spacing between words |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextWordSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextWordSpacing`](../document.lm2#L101428):**

```lm2
document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
```

**C implementation:** [pdfio-content.c:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1145)

Source: [pdfio-content.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-116) · [LMX adapter: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101415) · [pdfio-content.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1147) · [pdfio-content.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:116 (pdfio: pdfioContentSetTextWordSpacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-116) · [LMX adapter: document.lm2:101415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101415)


<a id="method-capi_2ba44347923507e0"></a>
## `pdfioContentSetTextXScaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `percent` | `double` | [in] Horizontal scaling in percent |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextXScaling ( pdfio_stream_t * st , double percent ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextXScaling`](../document.lm2#L101400):**

```lm2
document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
```

**C implementation:** [pdfio-content.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1158)

Source: [pdfio-content.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-117) · [LMX adapter: document.lm2:101393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101393) · [pdfio-content.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1160) · [pdfio-content.c:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:117 (pdfio: pdfioContentSetTextXScaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-117) · [LMX adapter: document.lm2:101393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101393)


<a id="method-capi_67d88a5d3f4d66eb"></a>
## `pdfioContentStroke`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | Writable PDF content stream receiving drawing or text operators and their operands. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentStroke ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentStroke`](../document.lm2#L102365):**

```lm2
document\pdf\pdfio\pdfioContentStroke(input_st)
```

<a id="worked-capi_67d88a5d3f4d66eb"></a>
**LMX example · `pdfioContentStroke`**

Record the answer from `pdfioContentStroke` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\pdf\pdfio\pdfioContentStroke(st)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [pdfio-content.c:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1171)

Source: [pdfio-content.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-118) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:118 (pdfio: pdfioContentStroke)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-118) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_bd3e56e483ff65c1"></a>
## `pdfioContentTextBegin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextBegin ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextBegin`](../document.lm2#L102370):**

```lm2
document\pdf\pdfio\pdfioContentTextBegin(input_st)
```

**C implementation:** [pdfio-content.c:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1182)

Source: [pdfio-content.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-119) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335) · [pdfio-content.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:119 (pdfio: pdfioContentTextBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-119) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_08756c8eda5dfd77"></a>
## `pdfioContentTextEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | Writable PDF content stream receiving drawing or text operators and their operands. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextEnd`](../document.lm2#L102375):**

```lm2
document\pdf\pdfio\pdfioContentTextEnd(input_st)
```

**C implementation:** [pdfio-content.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1194)

Source: [pdfio-content.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-120) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:120 (pdfio: pdfioContentTextEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-120) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_7c49212f4010fba2"></a>
## `pdfioContentTextMeasure`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@pdfio_obj_t` | [in] Font object created by @link pdfioFileCreateFontObjFromFile@ |
| `s` | `const: @char` | [in] UTF-8 string |
| `size` | `double` | [in] Font size/height |

**LMX result type:** `double`.

```c
extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioContentTextMeasure`](../document.lm2#L101185):**

```lm2
document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
```

**C implementation:** [pdfio-content.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1211)

Source: [pdfio-content.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-121) · [LMX adapter: document.lm2:101176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101176) · [pdfio-content.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1212) · [pdfio-content.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1213) · [pdfio-content.c:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1214)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:121 (pdfio: pdfioContentTextMeasure)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-121) · [LMX adapter: document.lm2:101176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101176)


<a id="method-capi_2a9729c147729077"></a>
## `pdfioContentTextMoveLine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `tx` | `double` | [in] X offset |
| `ty` | `double` | [in] Y offset |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextMoveLine ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextMoveLine`](../document.lm2#L101473):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
```

**C implementation:** [pdfio-content.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1339)

Source: [pdfio-content.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-122) · [LMX adapter: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101457) · [pdfio-content.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1340) · [pdfio-content.c:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1341) · [pdfio-content.c:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1342)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:122 (pdfio: pdfioContentTextMoveLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-122) · [LMX adapter: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101457)


<a id="method-capi_103b6013ebcf958c"></a>
## `pdfioContentTextMoveTo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `tx` | `double` | [in] X offset |
| `ty` | `double` | [in] Y offset |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextMoveTo ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextMoveTo`](../document.lm2#L101480):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
```

**C implementation:** [pdfio-content.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1353)

Source: [pdfio-content.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-123) · [LMX adapter: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101457) · [pdfio-content.c:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1354) · [pdfio-content.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1355) · [pdfio-content.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1356)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:123 (pdfio: pdfioContentTextMoveTo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-123) · [LMX adapter: document.lm2:101457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101457)


<a id="method-capi_24b7490dcaf81833"></a>
## `pdfioContentTextNewLine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextNewLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextNewLine`](../document.lm2#L102380):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLine(input_st)
```

**C implementation:** [pdfio-content.c:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1369)

Source: [pdfio-content.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-124) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335) · [pdfio-content.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1370)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:124 (pdfio: pdfioContentTextNewLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-124) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_239f77af6a6b69bf"></a>
## `pdfioContentTextNewLineShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `ws` | `double` | [in] Word spacing or `0.0` for none |
| `cs` | `double` | [in] Character spacing or `0.0` for none |
| `unicode` | `native_bool` | [in] Unicode text? |
| `s` | `const: @char` | [in] String to show |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextNewLineShow`](../document.lm2#L101673):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
```

**C implementation:** [pdfio-content.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1402)

Source: [pdfio-content.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-125) · [LMX adapter: document.lm2:101660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101660) · [pdfio-content.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1405) · [pdfio-content.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1407) · [pdfio-content.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1403) · [pdfio-content.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1406) · [pdfio-content.c:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1404)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:125 (pdfio: pdfioContentTextNewLineShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-125) · [LMX adapter: document.lm2:101660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101660)


<a id="method-capi_5b95c2427c2d51dc"></a>
## `pdfioContentTextNewLineShowf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `ws` | `double` | [in] Word spacing or `0.0` for none |
| `cs` | `double` | [in] Character spacing or `0.0` for none |
| `unicode` | `native_bool` | [in] Unicode text? |
| `format` | `const: @char` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioContentTextNewLineShowf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-content.c:1452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1452)

Source: [pdfio-content.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-126) · [LMX description: pdf_extra_pdfio.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-136) · [pdfio-content.c:1455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1455) · [pdfio-content.c:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1457) · [pdfio-content.c:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1453) · [pdfio-content.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1456) · [pdfio-content.c:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1458) · [pdfio-content.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1454)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:126 (pdfio: pdfioContentTextNewLineShowf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-126) · [LMX description: pdf_extra_pdfio.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-136)


<a id="method-capi_75cd13b37193d279"></a>
## `pdfioContentTextNextLine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextNextLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextNextLine`](../document.lm2#L102385):**

```lm2
document\pdf\pdfio\pdfioContentTextNextLine(input_st)
```

**C implementation:** [pdfio-content.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1383)

Source: [pdfio-content.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-127) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335) · [pdfio-content.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1384)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:127 (pdfio: pdfioContentTextNextLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-127) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_56b6686b30dd04be"></a>
## `pdfioContentTextShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `unicode` | `native_bool` | [in] Unicode text? |
| `s` | `const: @char` | [in] String to show |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextShow`](../document.lm2#L101723):**

```lm2
document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
```

**C implementation:** [pdfio-content.c:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1483)

Source: [pdfio-content.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-128) · [LMX adapter: document.lm2:101714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101714) · [pdfio-content.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1486) · [pdfio-content.c:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1484) · [pdfio-content.c:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1485)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:128 (pdfio: pdfioContentTextShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-128) · [LMX adapter: document.lm2:101714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101714)


<a id="method-capi_55c177b6b7717180"></a>
## `pdfioContentTextShowJustified`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `unicode` | `native_bool` | [in] Unicode text? |
| `num_fragments` | `size_t` | [in] Number of text fragments |
| `offsets` | `const: @double` | [in] Text offsets before fragments |
| `fragments` | `const_char_ptr_const_ptr` | [in] Text fragments |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextShowJustified`](../document.lm2#L101741):**

```lm2
document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
```

**C implementation:** [pdfio-content.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1549)

Source: [pdfio-content.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-130) · [LMX adapter: document.lm2:101728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101728) · [pdfio-content.c:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1554) · [pdfio-content.c:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1552) · [pdfio-content.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1553) · [pdfio-content.c:1550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1550) · [pdfio-content.c:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1551)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:130 (pdfio: pdfioContentTextShowJustified)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-130) · [LMX adapter: document.lm2:101728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101728)


<a id="method-capi_65eedb18d8721ca4"></a>
## `pdfioContentTextShowf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `unicode` | `native_bool` | [in] Unicode text? |
| `format` | `const: @char` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioContentTextShowf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-content.c:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1512)

Source: [pdfio-content.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-129) · [LMX description: pdf_extra_pdfio.lmx:140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-140) · [pdfio-content.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1515) · [pdfio-content.c:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1513) · [pdfio-content.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1514) · [pdfio-content.c:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:129 (pdfio: pdfioContentTextShowf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-129) · [LMX description: pdf_extra_pdfio.lmx:140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-140)


<a id="method-capi_dcea4bff082ebb68"></a>
## `pdfioDictClear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictClear`](../document.lm2#L100438):**

```lm2
document\pdf\pdfio\pdfioDictClear(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

Source: [pdfio.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-156) · [LMX adapter: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100431) · [pdfio-dict.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28) · [pdfio-dict.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-29)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:156 (pdfio: pdfioDictClear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-156) · [LMX adapter: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100431)


<a id="method-capi_28f401304fa125cf"></a>
## `pdfioDictCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `dict` | `@pdfio_dict_t` | [in] Original dictionary |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictCopy ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioDictCopy`](../document.lm2#L100979):**

```lm2
document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
```

**C implementation:** [pdfio-dict.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-71)

Source: [pdfio.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-157) · [LMX adapter: document.lm2:100972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100972) · [pdfio-dict.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-72) · [pdfio-dict.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:157 (pdfio: pdfioDictCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-157) · [LMX adapter: document.lm2:100972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100972)


<a id="method-capi_e5966116ce8840a5"></a>
## `pdfioDictCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioDictCreate`](../document.lm2#L102198):**

```lm2
document\pdf\pdfio\pdfioDictCreate(input_pdf)
```

**C implementation:** [pdfio-dict.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-157)

Source: [pdfio.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-158) · [LMX adapter: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102193)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:158 (pdfio: pdfioDictCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-158) · [LMX adapter: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102193)


<a id="method-capi_5311a9a5e732262c"></a>
## `pdfioDictGetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioDictGetArray`](../document.lm2#L100472):**

```lm2
document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

Source: [pdfio.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-159) · [LMX adapter: document.lm2:100465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100465) · [pdfio-dict.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267) · [pdfio-dict.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-268)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:159 (pdfio: pdfioDictGetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-159) · [LMX adapter: document.lm2:100465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100465)


<a id="method-capi_ff0235f42d6affb6"></a>
## `pdfioDictGetBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `length` | `@size_t` | [out] Length of value |

**LMX result type:** `@uchar`.

```c
extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Call shape [`pdfioDictGetBinary`](../document.lm2#L100676):**

```lm2
document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
```

**C implementation:** [pdfio-dict.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

Source: [pdfio.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-160) · [LMX adapter: document.lm2:100667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100667) · [pdfio-dict.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285) · [pdfio-dict.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-286) · [pdfio-dict.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-287)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:160 (pdfio: pdfioDictGetBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-160) · [LMX adapter: document.lm2:100667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100667)


<a id="method-capi_9e68e57ff023da41"></a>
## `pdfioDictGetBoolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictGetBoolean`](../document.lm2#L100444):**

```lm2
document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

Source: [pdfio.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-161) · [LMX adapter: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100431) · [pdfio-dict.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318) · [pdfio-dict.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-319)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:161 (pdfio: pdfioDictGetBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-161) · [LMX adapter: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100431)


<a id="method-capi_a413c6aa81077318"></a>
## `pdfioDictGetDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `time_t`.

```c
extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape [`pdfioDictGetDate`](../document.lm2#L100494):**

```lm2
document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

Source: [pdfio.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-162) · [LMX adapter: document.lm2:100487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100487) · [pdfio-dict.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336) · [pdfio-dict.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-337)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:162 (pdfio: pdfioDictGetDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-162) · [LMX adapter: document.lm2:100487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100487)


<a id="method-capi_2e2523a00a02bf11"></a>
## `pdfioDictGetDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioDictGetDict`](../document.lm2#L100399):**

```lm2
document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

Source: [pdfio.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-163) · [LMX adapter: document.lm2:100392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100392) · [pdfio-dict.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354) · [pdfio-dict.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:163 (pdfio: pdfioDictGetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-163) · [LMX adapter: document.lm2:100392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100392)


<a id="method-capi_7f28308c4830d8da"></a>
## `pdfioDictGetKey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `n` | `size_t` | [in] Pair index (`0`-based) |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioDictGetKey`](../document.lm2#L100715):**

```lm2
document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
```

**C implementation:** [pdfio-dict.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

Source: [pdfio.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-164) · [LMX adapter: document.lm2:100708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100708) · [pdfio-dict.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395) · [pdfio-dict.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:164 (pdfio: pdfioDictGetKey)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-164) · [LMX adapter: document.lm2:100708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100708)


<a id="method-capi_33a23cff58521e3b"></a>
## `pdfioDictGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioDictGetName`](../document.lm2#L100410):**

```lm2
document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

Source: [pdfio.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-165) · [LMX adapter: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100403) · [pdfio-dict.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407) · [pdfio-dict.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:165 (pdfio: pdfioDictGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-165) · [LMX adapter: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100403)


<a id="method-capi_2a874837a6573db7"></a>
## `pdfioDictGetNumPairs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | PDF dictionary whose number of name-value pairs is requested. † |

**LMX result type:** `size_t`.

```c
extern size_t pdfioDictGetNumPairs ( pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioDictGetNumPairs`](../document.lm2#L102116):**

```lm2
document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
```

<a id="worked-capi_2a874837a6573db7"></a>
**LMX example · `pdfioDictGetNumPairs`**

Compare the result of `pdfioDictGetNumPairs` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\pdf\pdfio\pdfioDictGetNumPairs(dict)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [pdfio-dict.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-427)

Source: [pdfio.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-166) · [LMX adapter: document.lm2:102111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:166 (pdfio: pdfioDictGetNumPairs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-166) · [LMX adapter: document.lm2:102111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102111)


<a id="method-capi_e689e203ad953e3d"></a>
## `pdfioDictGetNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `double`.

```c
extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioDictGetNumber`](../document.lm2#L100427):**

```lm2
document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

Source: [pdfio.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-167) · [LMX adapter: document.lm2:100420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100420) · [pdfio-dict.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438) · [pdfio-dict.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-439)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:167 (pdfio: pdfioDictGetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-167) · [LMX adapter: document.lm2:100420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100420)


<a id="method-capi_8d1da5fc2af4030c"></a>
## `pdfioDictGetObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioDictGetObj`](../document.lm2#L100483):**

```lm2
document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

Source: [pdfio.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-168) · [LMX adapter: document.lm2:100476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100476) · [pdfio-dict.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456) · [pdfio-dict.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-457)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:168 (pdfio: pdfioDictGetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-168) · [LMX adapter: document.lm2:100476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100476)


<a id="method-capi_01ea15476b91ddce"></a>
## `pdfioDictGetRect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `rect` | `@pdfio_rect_t` | [in] Rectangle |

**LMX result type:** `@pdfio_rect_t`.

```c
extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_rect_t *`.

**Call shape [`pdfioDictGetRect`](../document.lm2#L100649):**

```lm2
document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
```

**C implementation:** [pdfio-dict.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

Source: [pdfio.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-169) · [LMX adapter: document.lm2:100640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100640) · [pdfio-dict.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474) · [pdfio-dict.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-475) · [pdfio-dict.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-476)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:169 (pdfio: pdfioDictGetRect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-169) · [LMX adapter: document.lm2:100640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100640)


<a id="method-capi_450b4d135b979dfd"></a>
## `pdfioDictGetString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioDictGetString`](../document.lm2#L100416):**

```lm2
document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

Source: [pdfio.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-170) · [LMX adapter: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100403) · [pdfio-dict.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523) · [pdfio-dict.c:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:170 (pdfio: pdfioDictGetString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-170) · [LMX adapter: document.lm2:100403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100403)


<a id="method-capi_9495b9dd0e11908c"></a>
## `pdfioDictGetType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `pdfio_valtype_t`.

```c
extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Call shape [`pdfioDictGetType`](../document.lm2#L100461):**

```lm2
document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

Source: [pdfio.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-171) · [LMX adapter: document.lm2:100454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100454) · [pdfio-dict.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582) · [pdfio-dict.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-583)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:171 (pdfio: pdfioDictGetType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-171) · [LMX adapter: document.lm2:100454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100454)


<a id="method-capi_a4de7bb3787b64e7"></a>
## `pdfioDictIterateKeys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `cb` | `pdfio_dict_cb_t` | [in] Callback function |
| `cb_data` | `@` | [in] Callback data |

```c
extern void pdfioDictIterateKeys ( pdfio_dict_t * dict , pdfio_dict_cb_t cb , void * cb_data ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioDictIterateKeys`](../document.lm2#L100703):**

```lm2
document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
```

**C implementation:** [pdfio-dict.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-651)

Source: [pdfio.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-172) · [LMX adapter: document.lm2:100695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100695) · [pdfio-dict.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-653) · [pdfio-dict.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-654) · [pdfio-dict.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-652)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:172 (pdfio: pdfioDictIterateKeys)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-172) · [LMX adapter: document.lm2:100695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100695)


<a id="method-capi_de0f585b6029b62d"></a>
## `pdfioDictSetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `@pdfio_array_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetArray`](../document.lm2#L100573):**

```lm2
document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

Source: [pdfio.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-173) · [LMX adapter: document.lm2:100564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100564) · [pdfio-dict.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744) · [pdfio-dict.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-745) · [pdfio-dict.c:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-746)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:173 (pdfio: pdfioDictSetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-173) · [LMX adapter: document.lm2:100564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100564)


<a id="method-capi_abd578f3f8cadc6d"></a>
## `pdfioDictSetBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `const: @uchar` | [in] Value |
| `valuelen` | `size_t` | [in] Length of value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetBinary`](../document.lm2#L100531):**

```lm2
document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
```

**C implementation:** [pdfio-dict.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-769)

Source: [pdfio.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-174) · [LMX adapter: document.lm2:100520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100520) · [pdfio-dict.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-770) · [pdfio-dict.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-771) · [pdfio-dict.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-772) · [pdfio-dict.c:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-773)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:174 (pdfio: pdfioDictSetBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-174) · [LMX adapter: document.lm2:100520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100520)


<a id="method-capi_75c769e441c49f6c"></a>
## `pdfioDictSetBoolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `native_bool` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetBoolean`](../document.lm2#L100559):**

```lm2
document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

Source: [pdfio.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-175) · [LMX adapter: document.lm2:100550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100550) · [pdfio-dict.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806) · [pdfio-dict.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-807) · [pdfio-dict.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-808)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:175 (pdfio: pdfioDictSetBoolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-175) · [LMX adapter: document.lm2:100550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100550)


<a id="method-capi_e794d9a2ffe9cea6"></a>
## `pdfioDictSetDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `time_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetDate`](../document.lm2#L100690):**

```lm2
document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

Source: [pdfio.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-176) · [LMX adapter: document.lm2:100681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100681) · [pdfio-dict.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830) · [pdfio-dict.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-831) · [pdfio-dict.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-832)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:176 (pdfio: pdfioDictSetDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-176) · [LMX adapter: document.lm2:100681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100681)


<a id="method-capi_dc5e5c51091c2976"></a>
## `pdfioDictSetDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `@pdfio_dict_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetDict`](../document.lm2#L100601):**

```lm2
document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

Source: [pdfio.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-177) · [LMX adapter: document.lm2:100592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100592) · [pdfio-dict.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854) · [pdfio-dict.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-855) · [pdfio-dict.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:177 (pdfio: pdfioDictSetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-177) · [LMX adapter: document.lm2:100592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100592)


<a id="method-capi_d6c7b222bb8f3fab"></a>
## `pdfioDictSetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `const: @char` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetName`](../document.lm2#L100508):**

```lm2
document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

Source: [pdfio.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-178) · [LMX adapter: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100499) · [pdfio-dict.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878) · [pdfio-dict.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-879) · [pdfio-dict.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-880)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:178 (pdfio: pdfioDictSetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-178) · [LMX adapter: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100499)


<a id="method-capi_33fedf66778837c9"></a>
## `pdfioDictSetNull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetNull`](../document.lm2#L100450):**

```lm2
document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
```

**C implementation:** [pdfio-dict.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

Source: [pdfio.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-179) · [LMX adapter: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100431) · [pdfio-dict.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902) · [pdfio-dict.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-903)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:179 (pdfio: pdfioDictSetNull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-179) · [LMX adapter: document.lm2:100431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100431)


<a id="method-capi_a592f32ef6534d33"></a>
## `pdfioDictSetNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `double` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetNumber`](../document.lm2#L100545):**

```lm2
document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

Source: [pdfio.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-180) · [LMX adapter: document.lm2:100536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100536) · [pdfio-dict.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924) · [pdfio-dict.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-925) · [pdfio-dict.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-926)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:180 (pdfio: pdfioDictSetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-180) · [LMX adapter: document.lm2:100536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100536)


<a id="method-capi_cebb6605eb8c13ba"></a>
## `pdfioDictSetObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `@pdfio_obj_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetObj`](../document.lm2#L100615):**

```lm2
document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

Source: [pdfio.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-181) · [LMX adapter: document.lm2:100606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100606) · [pdfio-dict.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948) · [pdfio-dict.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-949) · [pdfio-dict.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-950)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:181 (pdfio: pdfioDictSetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-181) · [LMX adapter: document.lm2:100606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100606)


<a id="method-capi_6091de99c0c3604e"></a>
## `pdfioDictSetRect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `@pdfio_rect_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetRect`](../document.lm2#L100662):**

```lm2
document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

Source: [pdfio.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-182) · [LMX adapter: document.lm2:100653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100653) · [pdfio-dict.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973) · [pdfio-dict.c:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-974) · [pdfio-dict.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-975)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:182 (pdfio: pdfioDictSetRect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-182) · [LMX adapter: document.lm2:100653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100653)


<a id="method-capi_0ca0e8a64b666478"></a>
## `pdfioDictSetString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `value` | `const: @char` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetString`](../document.lm2#L100515):**

```lm2
document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
```

**C implementation:** [pdfio-dict.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

Source: [pdfio.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-183) · [LMX adapter: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100499) · [pdfio-dict.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002) · [pdfio-dict.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1003) · [pdfio-dict.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1004)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:183 (pdfio: pdfioDictSetString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-183) · [LMX adapter: document.lm2:100499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100499)


<a id="method-capi_7ded590aebc08b0b"></a>
## `pdfioDictSetStringf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const: @char` | [in] Key |
| `format` | `const: @char` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioDictSetStringf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-dict.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1026)

Source: [pdfio.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-184) · [LMX description: pdf_extra_pdfio.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-169) · [pdfio-dict.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1027) · [pdfio-dict.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1029) · [pdfio-dict.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1028) · [pdfio-dict.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1030)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:184 (pdfio: pdfioDictSetStringf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-184) · [LMX description: pdf_extra_pdfio.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-169)


<a id="method-capi_7079aad292a6be4e"></a>
## `pdfioFileAddOutputIntent`

Resource helpers...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `subtype` | `const: @char` | [in] Intent subtype (standard) |
| `condition` | `const: @char` | [in] Condition name or `NULL` for none |
| `cond_id` | `const: @char` | [in] Identifier such as registration name or `NULL` for none |
| `reg_name` | `const: @char` | [in] Registry URL or `NULL` for none |
| `info` | `const: @char` | [in] Description or `NULL` for none |
| `profile` | `@pdfio_obj_t` | [in] ICC profile object or `NULL` for none |

```c
extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileAddOutputIntent`](../document.lm2#L100817):**

```lm2
document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
```

**C implementation:** [pdfio-content.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1606)

Source: [pdfio-content.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-132) · [LMX adapter: document.lm2:100800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100800) · [pdfio-content.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-133) · [LMX adapter: document.lm2:100800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100800) · [pdfio-content.c:1610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1610) · [pdfio-content.c:1609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1609) · [pdfio-content.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1612) · [pdfio-content.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1607) · [pdfio-content.c:1613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1613) · [pdfio-content.c:1611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1611) · [pdfio-content.c:1608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1608)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:133 (pdfio: pdfioFileAddOutputIntent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-133) · [LMX adapter: document.lm2:100800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100800)


<a id="method-capi_8c7d83320cc8b4b1"></a>
## `pdfioFileClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioFileClose ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioFileClose`](../document.lm2#L102175):**

```lm2
document\pdf\pdfio\pdfioFileClose(input_pdf)
```

**C implementation:** [pdfio-file.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-113)

Source: [pdfio.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-186) · [LMX adapter: document.lm2:102170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102170)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:186 (pdfio: pdfioFileClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-186) · [LMX adapter: document.lm2:102170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102170)


<a id="method-capi_9bd08d6935a5b5fe"></a>
## `pdfioFileCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | [in] Filename |
| `version` | `const: @char` | [in] PDF version number or `NULL` for default (2.0) |
| `media_box` | `@pdfio_rect_t` | [in] Default MediaBox for pages |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox for pages |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileCreate`](../document.lm2#L100083):**

```lm2
document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
```

**C implementation:** [pdfio-file.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-224)

Source: [pdfio.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-187) · [LMX adapter: document.lm2:100068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100068) · [pdfio-file.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-228) · [pdfio-file.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-229) · [pdfio-file.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-230) · [pdfio-file.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-225) · [pdfio-file.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-227) · [pdfio-file.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-226)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:187 (pdfio: pdfioFileCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-187) · [LMX adapter: document.lm2:100068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100068)


<a id="method-capi_83678cc67e2bdbe3"></a>
## `pdfioFileCreateArrayObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `array` | `@pdfio_array_t` | [in] Object array |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateArrayObj ( pdfio_file_t * pdf , pdfio_array_t * array ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateArrayObj`](../document.lm2#L100967):**

```lm2
document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
```

**C implementation:** [pdfio-file.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-273)

Source: [pdfio.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-188) · [LMX adapter: document.lm2:100960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100960) · [pdfio-file.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-275) · [pdfio-file.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-274)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:188 (pdfio: pdfioFileCreateArrayObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-188) · [LMX adapter: document.lm2:100960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100960)


<a id="method-capi_8970ad8773ffa630"></a>
## `pdfioFileCreateFontObjFromBase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `name` | `const: @char` | [in] Font name |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateFontObjFromBase`](../document.lm2#L100727):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
```

**C implementation:** [pdfio-content.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1708)

Source: [pdfio-content.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-134) · [LMX adapter: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100720) · [pdfio-content.c:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1710) · [pdfio-content.c:1709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1709)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:134 (pdfio: pdfioFileCreateFontObjFromBase)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-134) · [LMX adapter: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100720)


<a id="method-capi_62d9dbc86026d62f"></a>
## `pdfioFileCreateFontObjFromData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `data` | `const: @` | [in] Font data in memory |
| `datasize` | `size_t` | [in] Size of font in memory |
| `unicode` | `native_bool` | [in] Force Unicode |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateFontObjFromData`](../document.lm2#L100914):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
```

**C implementation:** [pdfio-content.c:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1768)

Source: [pdfio-content.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-135) · [LMX adapter: document.lm2:100903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100903) · [pdfio-content.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1770) · [pdfio-content.c:1771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1771) · [pdfio-content.c:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1769) · [pdfio-content.c:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1772)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:135 (pdfio: pdfioFileCreateFontObjFromData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-135) · [LMX adapter: document.lm2:100903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100903)


<a id="method-capi_541b7818418f4d20"></a>
## `pdfioFileCreateFontObjFromFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `filename` | `const: @char` | [in] Filename |
| `unicode` | `native_bool` | [in] Force Unicode |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateFontObjFromFile`](../document.lm2#L100844):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
```

**C implementation:** [pdfio-content.c:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1843)

Source: [pdfio-content.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-136) · [LMX adapter: document.lm2:100835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100835) · [pdfio-content.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1845) · [pdfio-content.c:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1844) · [pdfio-content.c:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1846)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:136 (pdfio: pdfioFileCreateFontObjFromFile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-136) · [LMX adapter: document.lm2:100835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100835)


<a id="method-capi_9660ffe5004b27a6"></a>
## `pdfioFileCreateICCObjFromData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `data` | `const: @uchar` | [in] ICC profile buffer |
| `datalen` | `size_t` | [in] Length of ICC profile |
| `num_colors` | `size_t` | [in] Number of color components (1, 3, or 4) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateICCObjFromData`](../document.lm2#L100874):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
```

**C implementation:** [pdfio-content.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1927)

Source: [pdfio-content.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-137) · [LMX adapter: document.lm2:100863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100863) · [pdfio-content.c:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1929) · [pdfio-content.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1930) · [pdfio-content.c:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1931) · [pdfio-content.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1928)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:137 (pdfio: pdfioFileCreateICCObjFromData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-137) · [LMX adapter: document.lm2:100863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100863)


<a id="method-capi_732da73ede054eeb"></a>
## `pdfioFileCreateICCObjFromFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `filename` | `const: @char` | [in] Filename |
| `num_colors` | `size_t` | [in] Number of color components (1, 3, or 4) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateICCObjFromFile`](../document.lm2#L100858):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
```

**C implementation:** [pdfio-content.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1981)

Source: [pdfio-content.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-138) · [LMX adapter: document.lm2:100849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100849) · [pdfio-content.c:1983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1983) · [pdfio-content.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1984) · [pdfio-content.c:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1982)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:138 (pdfio: pdfioFileCreateICCObjFromFile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-138) · [LMX adapter: document.lm2:100849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100849)


<a id="method-capi_bcd8ecace4475d34"></a>
## `pdfioFileCreateImageObjFromData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `data` | `const: @uchar` | [in] Pointer to image data |
| `width` | `size_t` | [in] Width of image |
| `height` | `size_t` | [in] Height of image |
| `num_colors` | `size_t` | [in] Number of colors |
| `color_data` | `@pdfio_array_t` | [in] Colorspace data or `NULL` for default |
| `alpha` | `native_bool` | [in] `true` if data contains an alpha channel |
| `interpolate` | `native_bool` | [in] Interpolate image data? |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t width , size_t height , size_t num_colors , pdfio_array_t * color_data , bool alpha , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateImageObjFromData`](../document.lm2#L100898):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
```

**C implementation:** [pdfio-content.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2076)

Source: [pdfio-content.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-139) · [LMX adapter: document.lm2:100879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100879) · [pdfio-content.c:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2083) · [pdfio-content.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2082) · [pdfio-content.c:2078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2078) · [pdfio-content.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2080) · [pdfio-content.c:2084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2084) · [pdfio-content.c:2081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2081) · [pdfio-content.c:2077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2077) · [pdfio-content.c:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2079)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:139 (pdfio: pdfioFileCreateImageObjFromData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-139) · [LMX adapter: document.lm2:100879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100879)


<a id="method-capi_a680ea7c40fe031f"></a>
## `pdfioFileCreateImageObjFromFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `filename` | `const: @char` | [in] Filename |
| `interpolate` | `native_bool` | [in] Interpolate image data? |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateImageObjFromFile`](../document.lm2#L100831):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
```

**C implementation:** [pdfio-content.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2141)

Source: [pdfio-content.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-140) · [LMX adapter: document.lm2:100822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100822) · [pdfio-content.c:2143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2143) · [pdfio-content.c:2144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2144) · [pdfio-content.c:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2142)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:140 (pdfio: pdfioFileCreateImageObjFromFile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-140) · [LMX adapter: document.lm2:100822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100822)


<a id="method-capi_b0a89d4f8e4e2c25"></a>
## `pdfioFileCreateNameObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `name` | `const: @char` | [in] Name value |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateNameObj`](../document.lm2#L100733):**

```lm2
document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
```

**C implementation:** [pdfio-file.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-301)

Source: [pdfio.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-189) · [LMX adapter: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100720) · [pdfio-file.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-303) · [pdfio-file.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-302)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:189 (pdfio: pdfioFileCreateNameObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-189) · [LMX adapter: document.lm2:100720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100720)


<a id="method-capi_537d048bcaa53a6a"></a>
## `pdfioFileCreateNumberObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `number` | `double` | [in] Number value |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateNumberObj ( pdfio_file_t * pdf , double number ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateNumberObj`](../document.lm2#L100926):**

```lm2
document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
```

**C implementation:** [pdfio-file.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-332)

Source: [pdfio.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-190) · [LMX adapter: document.lm2:100919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100919) · [pdfio-file.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-334) · [pdfio-file.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-333)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:190 (pdfio: pdfioFileCreateNumberObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-190) · [LMX adapter: document.lm2:100919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100919)


<a id="method-capi_2c92acc93ae015b4"></a>
## `pdfioFileCreateObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `dict` | `@pdfio_dict_t` | [in] Object dictionary |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateObj ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateObj`](../document.lm2#L100990):**

```lm2
document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
```

**C implementation:** [pdfio-file.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-355)

Source: [pdfio.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-191) · [LMX adapter: document.lm2:100983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100983) · [pdfio-file.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-357) · [pdfio-file.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-356)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:191 (pdfio: pdfioFileCreateObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-191) · [LMX adapter: document.lm2:100983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100983)


<a id="method-capi_8bccf6e25ad6ec03"></a>
## `pdfioFileCreateOutput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_cb` | `pdfio_output_cb_t` | [in] Output callback function |
| `output_ctx` | `@` | [in] Output callback data |
| `version` | `const: @char` | [in] PDF version number or `NULL` for default (2.0) |
| `media_box` | `@pdfio_rect_t` | [in] Default MediaBox for pages |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox for pages |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileCreateOutput`](../document.lm2#L100158):**

```lm2
document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
```

**C implementation:** [pdfio-file.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-493)

Source: [pdfio.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-192) · [LMX adapter: document.lm2:100141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100141) · [pdfio-file.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-498) · [pdfio-file.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-499) · [pdfio-file.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-500) · [pdfio-file.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-497) · [pdfio-file.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-494) · [pdfio-file.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-495) · [pdfio-file.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-496)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:192 (pdfio: pdfioFileCreateOutput)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-192) · [LMX adapter: document.lm2:100141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100141)


<a id="method-capi_74341e051cc26654"></a>
## `pdfioFileCreatePage`

TODO: Add number, array, string, etc. versions of pdfioFileCreateObject?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |

**LMX result type:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape [`pdfioFileCreatePage`](../document.lm2#L101002):**

```lm2
document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
```

**C implementation:** [pdfio-file.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-513)

Source: [pdfio.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-193) · [LMX adapter: document.lm2:100994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100994) · [pdfio.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-194) · [LMX adapter: document.lm2:100994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100994) · [pdfio-file.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-514) · [pdfio-file.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-513)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:194 (pdfio: pdfioFileCreatePage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-194) · [LMX adapter: document.lm2:100994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100994)

<a id="scenario-more_data_pdfio_metadata"></a>
**Save a PDF and read its metadata**

Create a one-page PDF titled Field notes with explicit page dimensions. Even an empty page stream must be closed before closing the document.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"

PdfioMetadata:
    return: int
    run:
        document\pdf\pdfio\pdfio_rect_t: box
        box\x1 := 0
        box\y1 := 0
        box\x2 := 200
        box\y2 := 100
        @document\pdf\pdfio\pdfio_file_t: file := document\pdf\pdfioFileCreate("notes.pdf", "1.7", @box, @box, 0, 0)
        Standard\assert(file != 0)
        document\pdf\pdfioFileSetTitle(file, "Field notes")
        @document\pdf\pdfio\pdfio_dict_t: page := document\pdf\pdfioDictCreate(file)
        Standard\assert(page != 0)
        @document\pdf\pdfio\pdfio_stream_t: stream := document\pdf\pdfioFileCreatePage(file, page)
        Standard\assert(stream != 0)
        Standard\assert(document\pdf\pdfioStreamClose(stream))
        Standard\assert(document\pdf\pdfioFileClose(file))
        file := document\pdf\pdfioFileOpen("notes.pdf", 0, 0, 0, 0)
        Standard\assert(file != 0)
        Standard\assert(document\pdf\pdfioFileGetNumPages(file) = 1 && Standard\strcmp(document\pdf\pdfioFileGetTitle(file), "Field notes") = 0)
        Standard\assert(document\pdf\pdfioFileClose(file))
        Standard\assert(Standard\remove("notes.pdf") = 0)
        Standard\puts("PDF title: Field notes; pages: 1")
        return: 0
```

Reopen the PDF and check its title and page count. The title string belongs to the open file, so compare it before closing and deleting the PDF.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pdfio_metadata.lm3&lang=en&ref=main#line-1)


<a id="method-capi_abf103b33629f376"></a>
## `pdfioFileCreateStringObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `s` | `const: @char` | [in] String |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateStringObj`](../document.lm2#L100755):**

```lm2
document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
```

**C implementation:** [pdfio-file.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-592)

Source: [pdfio.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-195) · [LMX adapter: document.lm2:100748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100748) · [pdfio-file.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-593) · [pdfio-file.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-594)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:195 (pdfio: pdfioFileCreateStringObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-195) · [LMX adapter: document.lm2:100748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100748)


<a id="method-capi_dca4b105afdc5e09"></a>
## `pdfioFileCreateTemporary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | [in] Filename buffer |
| `bufsize` | `size_t` | [in] Size of filename buffer |
| `version` | `const: @char` | [in] PDF version number or `NULL` for default (2.0) |
| `media_box` | `@pdfio_rect_t` | [in] Default MediaBox for pages |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox for pages |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileCreateTemporary`](../document.lm2#L100180):**

```lm2
document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
```

**C implementation:** [pdfio-file.c:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-645)

Source: [pdfio.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-196) · [LMX adapter: document.lm2:100163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100163) · [pdfio-file.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-646) · [pdfio-file.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-647) · [pdfio-file.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-650) · [pdfio-file.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-651) · [pdfio-file.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-652) · [pdfio-file.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-649) · [pdfio-file.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-648)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:196 (pdfio: pdfioFileCreateTemporary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-196) · [LMX adapter: document.lm2:100163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100163)


<a id="method-capi_e47e272a28ab7f2e"></a>
## `pdfioFileFindObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `number` | `size_t` | [in] Object number (1 to N) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileFindObj ( pdfio_file_t * pdf , size_t number ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileFindObj`](../document.lm2#L101078):**

```lm2
document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
```

**C implementation:** [pdfio-file.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-770)

Source: [pdfio.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-197) · [LMX adapter: document.lm2:101071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101071) · [pdfio-file.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-772) · [pdfio-file.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-771)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:197 (pdfio: pdfioFileFindObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-197) · [LMX adapter: document.lm2:101071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101071)


<a id="method-capi_a617f56ae03191bc"></a>
## `pdfioFileGetAuthor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetAuthor`](../document.lm2#L102126):**

```lm2
document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
```

**C implementation:** [pdfio-file.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-843)

Source: [pdfio.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-198) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:198 (pdfio: pdfioFileGetAuthor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-198) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_49b3974d4832d03a"></a>
## `pdfioFileGetCatalog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioFileGetCatalog ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioFileGetCatalog`](../document.lm2#L102203):**

```lm2
document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
```

**C implementation:** [pdfio-file.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-856)

Source: [pdfio.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-199) · [LMX adapter: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102193)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:199 (pdfio: pdfioFileGetCatalog)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-199) · [LMX adapter: document.lm2:102193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102193)


<a id="method-capi_dda0ee773c21930c"></a>
## `pdfioFileGetCreationDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |

**LMX result type:** `time_t`.

```c
extern time_t pdfioFileGetCreationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape [`pdfioFileGetCreationDate`](../document.lm2#L102226):**

```lm2
document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
```

**C implementation:** [pdfio-file.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-867)

Source: [pdfio.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-200) · [LMX adapter: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102221) · [pdfio-file.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-868)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:200 (pdfio: pdfioFileGetCreationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-200) · [LMX adapter: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102221)


<a id="method-capi_0baacf83b9eef2e2"></a>
## `pdfioFileGetCreator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetCreator`](../document.lm2#L102131):**

```lm2
document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
```

**C implementation:** [pdfio-file.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-879)

Source: [pdfio.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-201) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:201 (pdfio: pdfioFileGetCreator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-201) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_81edc6144a9d8934"></a>
## `pdfioFileGetID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioFileGetID ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioFileGetID`](../document.lm2#L102189):**

```lm2
document\pdf\pdfio\pdfioFileGetID(input_pdf)
```

**C implementation:** [pdfio-file.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-890)

Source: [pdfio.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-202) · [LMX adapter: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102179)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:202 (pdfio: pdfioFileGetID)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-202) · [LMX adapter: document.lm2:102179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102179)


<a id="method-capi_191cf252350cbe23"></a>
## `pdfioFileGetKeywords`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetKeywords`](../document.lm2#L102136):**

```lm2
document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
```

**C implementation:** [pdfio-file.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-901)

Source: [pdfio.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-203) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:203 (pdfio: pdfioFileGetKeywords)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-203) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_2a3154217aa0ede6"></a>
## `pdfioFileGetLanguage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetLanguage`](../document.lm2#L102141):**

```lm2
document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
```

**C implementation:** [pdfio-file.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-919)

Source: [pdfio.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-204) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:204 (pdfio: pdfioFileGetLanguage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-204) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_a2625f64189c0220"></a>
## `pdfioFileGetModificationDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |

**LMX result type:** `time_t`.

```c
extern time_t pdfioFileGetModificationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape [`pdfioFileGetModificationDate`](../document.lm2#L102231):**

```lm2
document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
```

**C implementation:** [pdfio-file.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-930)

Source: [pdfio.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-205) · [LMX adapter: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102221) · [pdfio-file.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-931)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:205 (pdfio: pdfioFileGetModificationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-205) · [LMX adapter: document.lm2:102221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102221)


<a id="method-capi_d2d1e65c257cc68b"></a>
## `pdfioFileGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetName`](../document.lm2#L102146):**

```lm2
document\pdf\pdfio\pdfioFileGetName(input_pdf)
```

**C implementation:** [pdfio-file.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-942)

Source: [pdfio.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-206) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:206 (pdfio: pdfioFileGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-206) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_322089d78a78cf0b"></a>
## `pdfioFileGetNumObjs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |

**LMX result type:** `size_t`.

```c
extern size_t pdfioFileGetNumObjs ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioFileGetNumObjs`](../document.lm2#L102212):**

```lm2
document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
```

**C implementation:** [pdfio-file.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-953)

Source: [pdfio.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-207) · [LMX adapter: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102207) · [pdfio-file.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-954)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:207 (pdfio: pdfioFileGetNumObjs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-207) · [LMX adapter: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102207)


<a id="method-capi_0f84f2a6e707f7fe"></a>
## `pdfioFileGetNumPages`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `size_t`.

```c
extern size_t pdfioFileGetNumPages ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioFileGetNumPages`](../document.lm2#L102217):**

```lm2
document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
```

**C implementation:** [pdfio-file.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-965)

Source: [pdfio.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-208) · [LMX adapter: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102207)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:208 (pdfio: pdfioFileGetNumPages)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-208) · [LMX adapter: document.lm2:102207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102207)


<a id="method-capi_32042c636a7f8331"></a>
## `pdfioFileGetObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `n` | `size_t` | [in] Object index (starting at 0) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileGetObj ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileGetObj`](../document.lm2#L101061):**

```lm2
document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
```

**C implementation:** [pdfio-file.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-976)

Source: [pdfio.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-209) · [LMX adapter: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101054) · [pdfio-file.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-977) · [pdfio-file.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-976)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:209 (pdfio: pdfioFileGetObj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-209) · [LMX adapter: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101054)


<a id="method-capi_2ab1f53e766b754d"></a>
## `pdfioFileGetPage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `n` | `size_t` | [in] Page index (starting at 0) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileGetPage ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileGetPage`](../document.lm2#L101067):**

```lm2
document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
```

**C implementation:** [pdfio-file.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-991)

Source: [pdfio.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-210) · [LMX adapter: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101054) · [pdfio-file.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-992) · [pdfio-file.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-991)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:210 (pdfio: pdfioFileGetPage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-210) · [LMX adapter: document.lm2:101054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101054)


<a id="method-capi_2cf55b91a7bd2ac7"></a>
## `pdfioFileGetPermissions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `encryption` | `@pdfio_encryption_t` | [out] Type of encryption used or `NULL` to ignore |

**LMX result type:** `pdfio_permission_t`.

```c
extern pdfio_permission_t pdfioFileGetPermissions ( pdfio_file_t * pdf , pdfio_encryption_t * encryption ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_permission_t`.

**Call shape [`pdfioFileGetPermissions`](../document.lm2#L101014):**

```lm2
document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
```

**C implementation:** [pdfio-file.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1009)

Source: [pdfio.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-211) · [LMX adapter: document.lm2:101007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101007) · [pdfio-file.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1011) · [pdfio-file.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1010)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:211 (pdfio: pdfioFileGetPermissions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-211) · [LMX adapter: document.lm2:101007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101007)


<a id="method-capi_f7dd830c197fdd13"></a>
## `pdfioFileGetProducer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetProducer`](../document.lm2#L102151):**

```lm2
document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
```

**C implementation:** [pdfio-file.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1035)

Source: [pdfio.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-212) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:212 (pdfio: pdfioFileGetProducer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-212) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_bc819fc664b890e8"></a>
## `pdfioFileGetSubject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetSubject`](../document.lm2#L102156):**

```lm2
document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
```

**C implementation:** [pdfio-file.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1046)

Source: [pdfio.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-213) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:213 (pdfio: pdfioFileGetSubject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-213) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_5a1d4e5bcf60b5e4"></a>
## `pdfioFileGetTitle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetTitle`](../document.lm2#L102161):**

```lm2
document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
```

**C implementation:** [pdfio-file.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1057)

Source: [pdfio.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-214) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:214 (pdfio: pdfioFileGetTitle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-214) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_091a2bb6edade493"></a>
## `pdfioFileGetVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetVersion`](../document.lm2#L102166):**

```lm2
document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
```

**C implementation:** [pdfio-file.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1068)

Source: [pdfio.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-215) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121) · [pdfio-file.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1069)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:215 (pdfio: pdfioFileGetVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-215) · [LMX adapter: document.lm2:102121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102121)


<a id="method-capi_1c0b0a11ed43c41b"></a>
## `pdfioFileOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | [in] Filename |
| `password_cb` | `pdfio_password_cb_t` | [in] Password callback or `NULL` for none |
| `password_data` | `@` | Application context passed to the password callback when opening an encrypted PDF. † |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileOpen`](../document.lm2#L100101):**

```lm2
document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
```

**C implementation:** [pdfio-file.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1113)

Source: [pdfio.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-216) · [LMX adapter: document.lm2:100088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100088) · [pdfio-file.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1118) · [pdfio-file.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1119) · [pdfio-file.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1114) · [pdfio-file.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1115)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:216 (pdfio: pdfioFileOpen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-216) · [LMX adapter: document.lm2:100088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100088)


<a id="method-capi_03fd6e027cc3f3d9"></a>
## `pdfioFileSetAuthor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const: @char` | [in] Value |

```c
extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetAuthor`](../document.lm2#L100765):**

```lm2
document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

Source: [pdfio.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-217) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-file.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262) · [pdfio-file.c:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1263)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:217 (pdfio: pdfioFileSetAuthor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-217) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)


<a id="method-capi_b5e47a2de78ce8d2"></a>
## `pdfioFileSetCreationDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `time_t` | [in] Value |

```c
extern void pdfioFileSetCreationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetCreationDate`](../document.lm2#L101165):**

```lm2
document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1275)

Source: [pdfio.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-218) · [LMX adapter: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101159) · [pdfio-file.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1276) · [pdfio-file.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1277)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:218 (pdfio: pdfioFileSetCreationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-218) · [LMX adapter: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101159)


<a id="method-capi_f9f77c374fa85ccd"></a>
## `pdfioFileSetCreator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const: @char` | [in] Value |

```c
extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetCreator`](../document.lm2#L100771):**

```lm2
document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

Source: [pdfio.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-219) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-file.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289) · [pdfio-file.c:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1290)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:219 (pdfio: pdfioFileSetCreator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-219) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)


<a id="method-capi_568f9aab629f302c"></a>
## `pdfioFileSetKeywords`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const: @char` | [in] Value |

```c
extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetKeywords`](../document.lm2#L100777):**

```lm2
document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1302)

Source: [pdfio.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-220) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-file.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1303) · [pdfio-file.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:220 (pdfio: pdfioFileSetKeywords)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-220) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)


<a id="method-capi_f3d58a5d9e760e7e"></a>
## `pdfioFileSetLanguage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const: @char` | [in] Value |

```c
extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetLanguage`](../document.lm2#L100783):**

```lm2
document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1323)

Source: [pdfio.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-221) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-file.c:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1324) · [pdfio-file.c:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1325)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:221 (pdfio: pdfioFileSetLanguage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-221) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)


<a id="method-capi_e19fdbc3fba785f3"></a>
## `pdfioFileSetModificationDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `time_t` | [in] Value |

```c
extern void pdfioFileSetModificationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetModificationDate`](../document.lm2#L101171):**

```lm2
document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1336)

Source: [pdfio.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-222) · [LMX adapter: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101159) · [pdfio-file.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1337) · [pdfio-file.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1338)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:222 (pdfio: pdfioFileSetModificationDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-222) · [LMX adapter: document.lm2:101159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101159)


<a id="method-capi_c8fa7890f1fc5060"></a>
## `pdfioFileSetPermissions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `permissions` | `pdfio_permission_t` | [in] Use permissions |
| `encryption` | `pdfio_encryption_t` | [in] Type of encryption to use |
| `owner_password` | `const: @char` | [in] Owner password, if any |
| `user_password` | `const: @char` | [in] User password, if any |

**LMX result type:** `native_bool`.

```c
extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioFileSetPermissions`](../document.lm2#L100944):**

```lm2
document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
```

**C implementation:** [pdfio-file.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1358)

Source: [pdfio.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-223) · [LMX adapter: document.lm2:100931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100931) · [pdfio-file.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1361) · [pdfio-file.c:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1362) · [pdfio-file.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1359) · [pdfio-file.c:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1360) · [pdfio-file.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1363)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:223 (pdfio: pdfioFileSetPermissions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-223) · [LMX adapter: document.lm2:100931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100931)


<a id="method-capi_a83dc8964710e454"></a>
## `pdfioFileSetSubject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const: @char` | [in] Value |

```c
extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetSubject`](../document.lm2#L100789):**

```lm2
document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1393)

Source: [pdfio.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-224) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-file.c:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1394) · [pdfio-file.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1395)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:224 (pdfio: pdfioFileSetSubject)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-224) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)


<a id="method-capi_e0d9dd90df18127f"></a>
## `pdfioFileSetTitle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const: @char` | [in] Value |

```c
extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetTitle`](../document.lm2#L100795):**

```lm2
document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
```

**C implementation:** [pdfio-file.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

Source: [pdfio.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-225) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759) · [pdfio-file.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407) · [pdfio-file.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1408)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:225 (pdfio: pdfioFileSetTitle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-225) · [LMX adapter: document.lm2:100759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100759)


<a id="method-capi_663a1ea8da87e7af"></a>
## `pdfioImageGetBytesPerLine`

Image object helpers...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Image object |

**LMX result type:** `size_t`.

```c
extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioImageGetBytesPerLine`](../document.lm2#L102302):**

```lm2
document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
```

<a id="worked-capi_663a1ea8da87e7af"></a>
**LMX example · `pdfioImageGetBytesPerLine`**

Compare the result of `pdfioImageGetBytesPerLine` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\pdf\pdfio\pdfioImageGetBytesPerLine(obj)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [pdfio-content.c:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2221)

Source: [pdfio-content.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-142) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296) · [pdfio-content.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-143) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296) · [pdfio-content.c:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2222)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:143 (pdfio: pdfioImageGetBytesPerLine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-143) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296)


<a id="method-capi_e08c9a4261551b90"></a>
## `pdfioImageGetHeight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | PDF image object containing its pixel dimensions and encoded image stream. † |

**LMX result type:** `double`.

```c
extern double pdfioImageGetHeight ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioImageGetHeight`](../document.lm2#L102260):**

```lm2
document\pdf\pdfio\pdfioImageGetHeight(input_obj)
```

**C implementation:** [pdfio-content.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2293)

Source: [pdfio-content.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-144) · [LMX adapter: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102255)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:144 (pdfio: pdfioImageGetHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-144) · [LMX adapter: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102255)


<a id="method-capi_a8bfb63f2398818a"></a>
## `pdfioImageGetWidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | PDF image object containing its pixel dimensions and encoded image stream. † |

**LMX result type:** `double`.

```c
extern double pdfioImageGetWidth ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioImageGetWidth`](../document.lm2#L102265):**

```lm2
document\pdf\pdfio\pdfioImageGetWidth(input_obj)
```

**C implementation:** [pdfio-content.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2307)

Source: [pdfio-content.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-145) · [LMX adapter: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102255)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:145 (pdfio: pdfioImageGetWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-145) · [LMX adapter: document.lm2:102255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102255)


<a id="method-capi_34c9ef56968a2b02"></a>
## `pdfioObjClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioObjClose ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioObjClose`](../document.lm2#L102274):**

```lm2
document\pdf\pdfio\pdfioObjClose(input_obj)
```

**C implementation:** [pdfio-object.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-19)

Source: [pdfio.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-227) · [LMX adapter: document.lm2:102269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102269)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:227 (pdfio: pdfioObjClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-227) · [LMX adapter: document.lm2:102269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102269)


<a id="method-capi_e7def77c0216898d"></a>
## `pdfioObjCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `srcobj` | `@pdfio_obj_t` | [in] Object to copy |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioObjCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcobj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioObjCopy`](../document.lm2#L101038):**

```lm2
document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
```

**C implementation:** [pdfio-object.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

Source: [pdfio.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-228) · [LMX adapter: document.lm2:101031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101031) · [pdfio-object.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62) · [pdfio-object.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-63)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:228 (pdfio: pdfioObjCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-228) · [LMX adapter: document.lm2:101031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101031)


<a id="method-capi_7a06f2cece8653a8"></a>
## `pdfioObjCreateStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Object |
| `compression` | `pdfio_filter_t` | [in] Type of compression to apply |

**LMX result type:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioObjCreateStream ( pdfio_obj_t * obj , pdfio_filter_t compression ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape [`pdfioObjCreateStream`](../document.lm2#L101209):**

```lm2
document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
```

**C implementation:** [pdfio-object.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-158)

Source: [pdfio.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-229) · [LMX adapter: document.lm2:101202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101202) · [pdfio-object.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-160) · [pdfio-object.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:229 (pdfio: pdfioObjCreateStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-229) · [LMX adapter: document.lm2:101202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101202)


<a id="method-capi_b1d8f3725e17f6ff"></a>
## `pdfioObjGetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioObjGetArray ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioObjGetArray`](../document.lm2#L102283):**

```lm2
document\pdf\pdfio\pdfioObjGetArray(input_obj)
```

**C implementation:** [pdfio-object.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-252)

Source: [pdfio.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-230) · [LMX adapter: document.lm2:102278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102278)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:230 (pdfio: pdfioObjGetArray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-230) · [LMX adapter: document.lm2:102278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102278)


<a id="method-capi_58d42c4a492e5772"></a>
## `pdfioObjGetDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioObjGetDict ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioObjGetDict`](../document.lm2#L102292):**

```lm2
document\pdf\pdfio\pdfioObjGetDict(input_obj)
```

**C implementation:** [pdfio-object.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-272)

Source: [pdfio.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-231) · [LMX adapter: document.lm2:102287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102287)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:231 (pdfio: pdfioObjGetDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-231) · [LMX adapter: document.lm2:102287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102287)


<a id="method-capi_0181f98d2d295c21"></a>
## `pdfioObjGetGeneration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `ushort`.

```c
extern unsigned short pdfioObjGetGeneration ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `unsigned short`.

**Call shape [`pdfioObjGetGeneration`](../document.lm2#L102321):**

```lm2
document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
```

**C implementation:** [pdfio-object.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-303)

Source: [pdfio.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-232) · [LMX adapter: document.lm2:102316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102316)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:232 (pdfio: pdfioObjGetGeneration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-232) · [LMX adapter: document.lm2:102316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102316)


<a id="method-capi_b90ea813a21b7f01"></a>
## `pdfioObjGetLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `size_t`.

```c
extern size_t pdfioObjGetLength ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioObjGetLength`](../document.lm2#L102307):**

```lm2
document\pdf\pdfio\pdfioObjGetLength(input_obj)
```

<a id="worked-capi_b90ea813a21b7f01"></a>
**LMX example · `pdfioObjGetLength`**

Compare the result of `pdfioObjGetLength` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\pdf\pdfio\pdfioObjGetLength(obj)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [pdfio-object.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-314)

Source: [pdfio.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-233) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:233 (pdfio: pdfioObjGetLength)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-233) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296)


<a id="method-capi_53ab49c41b1c5ba9"></a>
## `pdfioObjGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioObjGetName`](../document.lm2#L102241):**

```lm2
document\pdf\pdfio\pdfioObjGetName(input_obj)
```

**C implementation:** [pdfio-object.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-359)

Source: [pdfio.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-234) · [LMX adapter: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:234 (pdfio: pdfioObjGetName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-234) · [LMX adapter: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102236)


<a id="method-capi_6656f1208ec031d1"></a>
## `pdfioObjGetNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `size_t`.

```c
extern size_t pdfioObjGetNumber ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioObjGetNumber`](../document.lm2#L102312):**

```lm2
document\pdf\pdfio\pdfioObjGetNumber(input_obj)
```

**C implementation:** [pdfio-object.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-379)

Source: [pdfio.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-235) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:235 (pdfio: pdfioObjGetNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-235) · [LMX adapter: document.lm2:102296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102296)


<a id="method-capi_347c30898d7522d0"></a>
## `pdfioObjGetSubtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioObjGetSubtype`](../document.lm2#L102246):**

```lm2
document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
```

**C implementation:** [pdfio-object.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-403)

Source: [pdfio.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-236) · [LMX adapter: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:236 (pdfio: pdfioObjGetSubtype)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-236) · [LMX adapter: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102236)


<a id="method-capi_407e8f1f96cca2c1"></a>
## `pdfioObjGetType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `const: @char`.

```c
extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioObjGetType`](../document.lm2#L102251):**

```lm2
document\pdf\pdfio\pdfioObjGetType(input_obj)
```

**C implementation:** [pdfio-object.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-433)

Source: [pdfio.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-237) · [LMX adapter: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:237 (pdfio: pdfioObjGetType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-237) · [LMX adapter: document.lm2:102236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102236)


<a id="method-capi_c66df76a41024d38"></a>
## `pdfioObjOpenStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Object |
| `decode` | `native_bool` | [in] Decode/decompress data? |

**LMX result type:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioObjOpenStream ( pdfio_obj_t * obj , bool decode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape [`pdfioObjOpenStream`](../document.lm2#L101197):**

```lm2
document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
```

**C implementation:** [pdfio-object.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-562)

Source: [pdfio.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-238) · [LMX adapter: document.lm2:101190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101190) · [pdfio-object.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-563) · [pdfio-object.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-562)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:238 (pdfio: pdfioObjOpenStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-238) · [LMX adapter: document.lm2:101190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101190)


<a id="method-capi_3083fee127addc05"></a>
## `pdfioPageCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `srcpage` | `@pdfio_obj_t` | [in] Source page |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcpage ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioPageCopy`](../document.lm2#L101049):**

```lm2
document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
```

**C implementation:** [pdfio-page.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

Source: [pdfio.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-240) · [LMX adapter: document.lm2:101042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101042) · [pdfio-page.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25) · [pdfio-page.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-26)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:240 (pdfio: pdfioPageCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-240) · [LMX adapter: document.lm2:101042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101042)


<a id="method-capi_0636184d04090281"></a>
## `pdfioPageDictAddColorSpace`

Page dictionary helpers...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |
| `name` | `const: @char` | [in] Color space name |
| `data` | `@pdfio_array_t` | [in] Color space array |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioPageDictAddColorSpace`](../document.lm2#L100587):**

```lm2
document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
```

**C implementation:** [pdfio-content.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2333)

Source: [pdfio-content.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-147) · [LMX adapter: document.lm2:100577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100577) · [pdfio-content.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-148) · [LMX adapter: document.lm2:100577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100577) · [pdfio-content.c:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2336) · [pdfio-content.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2334) · [pdfio-content.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:148 (pdfio: pdfioPageDictAddColorSpace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-148) · [LMX adapter: document.lm2:100577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100577)


<a id="method-capi_594e29f8a624b1d9"></a>
## `pdfioPageDictAddFont`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |
| `name` | `const: @char` | [in] Font name; must not contain spaces |
| `obj` | `@pdfio_obj_t` | [in] Font object |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioPageDictAddFont`](../document.lm2#L100628):**

```lm2
document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
```

**C implementation:** [pdfio-content.c:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2379)

Source: [pdfio-content.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-149) · [LMX adapter: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100619) · [pdfio-content.c:2380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2380) · [pdfio-content.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2381) · [pdfio-content.c:2382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2382)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:149 (pdfio: pdfioPageDictAddFont)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-149) · [LMX adapter: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100619)


<a id="method-capi_a7de139d690938e1"></a>
## `pdfioPageDictAddImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |
| `name` | `const: @char` | [in] Image name |
| `obj` | `@pdfio_obj_t` | [in] Image object |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioPageDictAddImage`](../document.lm2#L100635):**

```lm2
document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
```

**C implementation:** [pdfio-content.c:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2422)

Source: [pdfio-content.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-150) · [LMX adapter: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100619) · [pdfio-content.c:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2423) · [pdfio-content.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2424) · [pdfio-content.c:2425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2425)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio-content.h:150 (pdfio: pdfioPageDictAddImage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.h&lang=en#line-150) · [LMX adapter: document.lm2:100619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100619)


<a id="method-capi_1e072020267469b5"></a>
## `pdfioPageGetNumStreams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `page` | `@pdfio_obj_t` | [in] Page object |

**LMX result type:** `size_t`.

```c
extern size_t pdfioPageGetNumStreams ( pdfio_obj_t * page ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape [`pdfioPageGetNumStreams`](../document.lm2#L102330):**

```lm2
document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
```

**C implementation:** [pdfio-page.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-141)

Source: [pdfio.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-241) · [LMX adapter: document.lm2:102325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102325) · [pdfio-page.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-142)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:241 (pdfio: pdfioPageGetNumStreams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-241) · [LMX adapter: document.lm2:102325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102325)


<a id="method-capi_efb75499db865525"></a>
## `pdfioPageOpenStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `page` | `@pdfio_obj_t` | [in] Page object |
| `n` | `size_t` | [in] Stream index (0-based) |
| `decode` | `native_bool` | [in] `true` to decode/decompress stream |

**LMX result type:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioPageOpenStream ( pdfio_obj_t * page , size_t n , bool decode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape [`pdfioPageOpenStream`](../document.lm2#L101223):**

```lm2
document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
```

**C implementation:** [pdfio-page.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-162)

Source: [pdfio.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-242) · [LMX adapter: document.lm2:101214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101214) · [pdfio-page.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-165) · [pdfio-page.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-164) · [pdfio-page.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-163)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:242 (pdfio: pdfioPageOpenStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-242) · [LMX adapter: document.lm2:101214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101214)


<a id="method-capi_b25329a67df41f71"></a>
## `pdfioStreamClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | Open PDF object stream whose read or write resources are finalized and released. † |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamClose`](../document.lm2#L102390):**

```lm2
document\pdf\pdfio\pdfioStreamClose(input_st)
```

<a id="worked-capi_b25329a67df41f71"></a>
**LMX example · `pdfioStreamClose`**

Record the answer from `pdfioStreamClose` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\pdf\pdfio\pdfioStreamClose(st)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [pdfio-stream.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-28)

Source: [pdfio.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-244) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:244 (pdfio: pdfioStreamClose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-244) · [LMX adapter: document.lm2:102335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102335)


<a id="method-capi_73b1d76620870f54"></a>
## `pdfioStreamConsume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `bytes` | `size_t` | [in] Number of bytes to consume |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamConsume ( pdfio_stream_t * st , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamConsume`](../document.lm2#L101842):**

```lm2
document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
```

**C implementation:** [pdfio-stream.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-347)

Source: [pdfio.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-245) · [LMX adapter: document.lm2:101835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101835) · [pdfio-stream.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-348) · [pdfio-stream.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-347)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:245 (pdfio: pdfioStreamConsume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-245) · [LMX adapter: document.lm2:101835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101835)


<a id="method-capi_a2721e1c2d10c5d6"></a>
## `pdfioStreamGetToken`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `buffer` | `@char` | [in] String buffer |
| `bufsize` | `size_t` | [in] Size of string buffer |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamGetToken ( pdfio_stream_t * st , char * buffer , size_t bufsize ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamGetToken`](../document.lm2#L101830):**

```lm2
document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
```

**C implementation:** [pdfio-stream.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-395)

Source: [pdfio.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-246) · [LMX adapter: document.lm2:101821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101821) · [pdfio-stream.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-397) · [pdfio-stream.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-398) · [pdfio-stream.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:246 (pdfio: pdfioStreamGetToken)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-246) · [LMX adapter: document.lm2:101821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101821)


<a id="method-capi_f1b50d6a0e77034a"></a>
## `pdfioStreamPeek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `buffer` | `@` | [in] Buffer |
| `bytes` | `size_t` | [in] Size of buffer |

**LMX result type:** `native_ssize_t`.

```c
extern ssize_t pdfioStreamPeek ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `ssize_t`.

**Call shape [`pdfioStreamPeek`](../document.lm2#L101809):**

```lm2
document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
```

**C implementation:** [pdfio-stream.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-661)

Source: [pdfio.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-247) · [LMX adapter: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101800) · [pdfio-stream.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-662) · [pdfio-stream.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-663) · [pdfio-stream.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-661)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:247 (pdfio: pdfioStreamPeek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-247) · [LMX adapter: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101800)


<a id="method-capi_fe9c9099165e144e"></a>
## `pdfioStreamPrintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `format` | `const: @char` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioStreamPrintf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-stream.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-712)

Source: [pdfio.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-248) · [LMX description: pdf_extra_pdfio.lmx:242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-242) · [pdfio-stream.c:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-714) · [pdfio-stream.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-713) · [pdfio-stream.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-715)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:248 (pdfio: pdfioStreamPrintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-248) · [LMX description: pdf_extra_pdfio.lmx:242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-242)


<a id="method-capi_9577cb75de8d6e2a"></a>
## `pdfioStreamPutChar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `ch` | `int` | [in] Character |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamPutChar ( pdfio_stream_t * st , int ch ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamPutChar`](../document.lm2#L101685):**

```lm2
document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
```

**C implementation:** [pdfio-stream.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-740)

Source: [pdfio.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-249) · [LMX adapter: document.lm2:101678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101678) · [pdfio-stream.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-741) · [pdfio-stream.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-740)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:249 (pdfio: pdfioStreamPutChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-249) · [LMX adapter: document.lm2:101678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101678)


<a id="method-capi_be635a34b8fe5100"></a>
## `pdfioStreamPuts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `s` | `const: @char` | [in] Literal string |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamPuts`](../document.lm2#L101252):**

```lm2
document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
```

**C implementation:** [pdfio-stream.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-760)

Source: [pdfio.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-250) · [LMX adapter: document.lm2:101245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101245) · [pdfio-stream.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-761) · [pdfio-stream.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-760)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:250 (pdfio: pdfioStreamPuts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-250) · [LMX adapter: document.lm2:101245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101245)


<a id="method-capi_37f9b05a7022d43a"></a>
## `pdfioStreamRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `buffer` | `@` | [in] Buffer |
| `bytes` | `size_t` | [in] Bytes to read |

**LMX result type:** `native_ssize_t`.

```c
extern ssize_t pdfioStreamRead ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `ssize_t`.

**Call shape [`pdfioStreamRead`](../document.lm2#L101816):**

```lm2
document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
```

**C implementation:** [pdfio-stream.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-780)

Source: [pdfio.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-251) · [LMX adapter: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101800) · [pdfio-stream.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-782) · [pdfio-stream.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-783) · [pdfio-stream.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-781)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:251 (pdfio: pdfioStreamRead)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-251) · [LMX adapter: document.lm2:101800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101800)


<a id="method-capi_b62dbe94266a35d7"></a>
## `pdfioStreamWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `buffer` | `const: @` | [in] Data to write |
| `bytes` | `size_t` | [in] Number of bytes to write |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamWrite`](../document.lm2#L101315):**

```lm2
document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
```

**C implementation:** [pdfio-stream.c:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-846)

Source: [pdfio.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-252) · [LMX adapter: document.lm2:101306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101306) · [pdfio-stream.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-848) · [pdfio-stream.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-849) · [pdfio-stream.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-847)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:252 (pdfio: pdfioStreamWrite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-252) · [LMX adapter: document.lm2:101306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101306)


<a id="method-capi_8f39231666704616"></a>
## `pdfioStringCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `s` | `const: @char` | [in] Nul-terminated string |

**LMX result type:** `@char`.

```c
extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Call shape [`pdfioStringCreate`](../document.lm2#L100744):**

```lm2
document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
```

**C implementation:** [pdfio-string.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-717)

Source: [pdfio.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-254) · [LMX adapter: document.lm2:100737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100737) · [pdfio-string.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-718) · [pdfio-string.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-719)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:254 (pdfio: pdfioStringCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-254) · [LMX adapter: document.lm2:100737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100737)


<a id="method-capi_c9bc6f4ed40c468d"></a>
## `pdfioStringCreatef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `format` | `const: @char` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional args as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Call form `pdfioStringCreatef`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-string.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-793)

Source: [pdfio.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-255) · [LMX description: pdf_extra_pdfio.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-248) · [pdfio-string.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-795) · [pdfio-string.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-794) · [pdfio-string.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-796)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: pdfio.h:255 (pdfio: pdfioStringCreatef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio.h&lang=en#line-255) · [LMX description: pdf_extra_pdfio.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fpdf_extra_pdfio.lmx&lang=en#line-248)


<a id="method-capi_7cc0b7c7aa248637"></a>
## `ttfCreate`

Functions...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | [in] Filename |
| `idx` | `size_t` | [in] Font number to create in collection (0-based) |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback or `NULL` to log to stderr |
| `err_data` | `@` | [in] Error callback data |

**LMX result type:** `@ttf_t`.

```c
extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Native result:** `ttf_t *`.

**Call shape [`ttfCreate`](../document.lm2#L100118):**

```lm2
document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
```

**C implementation:** [ttf.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-342)

Source: [ttf.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-79) · [LMX adapter: document.lm2:100106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100106) · [ttf.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-83) · [LMX adapter: document.lm2:100106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100106) · [ttf.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-344) · [ttf.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-345) · [ttf.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-342) · [ttf.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:83 (pdfio: ttfCreate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-83) · [LMX adapter: document.lm2:100106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100106)


<a id="method-capi_ca483cd1b5c50341"></a>
## `ttfCreateData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | [in] Buffer |
| `data_size` | `size_t` | [in] Size of buffer in bytes |
| `idx` | `size_t` | [in] Font number to create in collection (0-based) |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback or `NULL` to log to stderr |
| `err_data` | `@` | [in] Error callback data |

**LMX result type:** `@ttf_t`.

```c
extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Native result:** `ttf_t *`.

**Call shape [`ttfCreateData`](../document.lm2#L100136):**

```lm2
document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
```

**C implementation:** [ttf.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

Source: [ttf.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-84) · [LMX adapter: document.lm2:100123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100123) · [ttf.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390) · [ttf.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-391) · [ttf.c:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-393) · [ttf.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-394) · [ttf.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-392)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:84 (pdfio: ttfCreateData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-84) · [LMX adapter: document.lm2:100123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-100123)


<a id="method-capi_ebe7fc22008a296f"></a>
## `ttfDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

```c
extern void ttfDelete ( ttf_t * font )
```

**Native result:** `void`.

**Call shape [`ttfDelete`](../document.lm2#L102511):**

```lm2
document\pdf\pdfio\ttfDelete(input_font)
```

**C implementation:** [ttf.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-415)

Source: [ttf.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-85) · [LMX adapter: document.lm2:102507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102507)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:85 (pdfio: ttfDelete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-85) · [LMX adapter: document.lm2:102507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102507)


<a id="method-capi_507901e4d377d1b0"></a>
## `ttfGetAscent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `int`.

```c
extern int ttfGetAscent ( ttf_t * font )
```

**Native result:** `int`.

**Call shape [`ttfGetAscent`](../document.lm2#L102433):**

```lm2
document\pdf\pdfio\ttfGetAscent(input_font)
```

**C implementation:** [ttf.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-452)

Source: [ttf.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-86) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:86 (pdfio: ttfGetAscent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-86) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)


<a id="method-capi_3a08f36611769fa8"></a>
## `ttfGetBounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |
| `bounds` | `@ttf_rect_t` | [in] Bounds buffer |

**LMX result type:** `@ttf_rect_t`.

```c
extern ttf_rect_t * ttfGetBounds ( ttf_t * font , ttf_rect_t * bounds )
```

**Native result:** `ttf_rect_t *`.

**Call shape [`ttfGetBounds`](../document.lm2#L101894):**

```lm2
document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
```

**C implementation:** [ttf.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-467)

Source: [ttf.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-87) · [LMX adapter: document.lm2:101887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101887) · [ttf.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-468) · [ttf.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:87 (pdfio: ttfGetBounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-87) · [LMX adapter: document.lm2:101887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101887)


<a id="method-capi_76b2cc8cc8b4439f"></a>
## `ttfGetCMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |
| `num_cmap` | `@size_t` | [out] Number of entries in table |

**LMX result type:** `const: @int`.

```c
extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )
```

**Native result:** `const int *`.

**Call shape [`ttfGetCMap`](../document.lm2#L101882):**

```lm2
document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
```

**C implementation:** [ttf.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

Source: [ttf.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-88) · [LMX adapter: document.lm2:101875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101875) · [ttf.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504) · [ttf.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:88 (pdfio: ttfGetCMap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-88) · [LMX adapter: document.lm2:101875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101875)


<a id="method-capi_758866442027eea6"></a>
## `ttfGetCapHeight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `int`.

```c
extern int ttfGetCapHeight ( ttf_t * font )
```

**Native result:** `int`.

**Call shape [`ttfGetCapHeight`](../document.lm2#L102438):**

```lm2
document\pdf\pdfio\ttfGetCapHeight(input_font)
```

**C implementation:** [ttf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-493)

Source: [ttf.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-89) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:89 (pdfio: ttfGetCapHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-89) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)


<a id="method-capi_913a7cbf7661a70c"></a>
## `ttfGetCopyright`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `const: @char`.

```c
extern const char * ttfGetCopyright ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetCopyright`](../document.lm2#L102400):**

```lm2
document\pdf\pdfio\ttfGetCopyright(input_font)
```

**C implementation:** [ttf.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-526)

Source: [ttf.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-90) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:90 (pdfio: ttfGetCopyright)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-90) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)


<a id="method-capi_ea56518d38e0bb4c"></a>
## `ttfGetDescent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `int`.

```c
extern int ttfGetDescent ( ttf_t * font )
```

**Native result:** `int`.

**Call shape [`ttfGetDescent`](../document.lm2#L102443):**

```lm2
document\pdf\pdfio\ttfGetDescent(input_font)
```

**C implementation:** [ttf.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-537)

Source: [ttf.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-91) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:91 (pdfio: ttfGetDescent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-91) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)


<a id="method-capi_486997861e5fab56"></a>
## `ttfGetExtents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |
| `size` | `float` | [in] Font size |
| `s` | `const: @char` | [in] String |
| `extents` | `@ttf_rect_t` | [out] Extents of the string |

**LMX result type:** `@ttf_rect_t`.

```c
extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )
```

**Native result:** `ttf_rect_t *`.

**Call shape [`ttfGetExtents`](../document.lm2#L101858):**

```lm2
document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
```

**C implementation:** [ttf.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-554)

Source: [ttf.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-92) · [LMX adapter: document.lm2:101847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101847) · [ttf.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-558) · [ttf.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-555) · [ttf.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-557) · [ttf.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-556)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:92 (pdfio: ttfGetExtents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-92) · [LMX adapter: document.lm2:101847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101847)


<a id="method-capi_757474180b249c6d"></a>
## `ttfGetFamily`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `const: @char`.

```c
extern const char * ttfGetFamily ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetFamily`](../document.lm2#L102405):**

```lm2
document\pdf\pdfio\ttfGetFamily(input_font)
```

**C implementation:** [ttf.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-650)

Source: [ttf.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-93) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:93 (pdfio: ttfGetFamily)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-93) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)


<a id="method-capi_67c414ed3a794da3"></a>
## `ttfGetItalicAngle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `float`.

```c
extern float ttfGetItalicAngle ( ttf_t * font )
```

**Native result:** `float`.

**Call shape [`ttfGetItalicAngle`](../document.lm2#L102424):**

```lm2
document\pdf\pdfio\ttfGetItalicAngle(input_font)
```

**C implementation:** [ttf.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-661)

Source: [ttf.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-94) · [LMX adapter: document.lm2:102419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102419)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:94 (pdfio: ttfGetItalicAngle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-94) · [LMX adapter: document.lm2:102419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102419)


<a id="method-capi_c1df1181096df88e"></a>
## `ttfGetMaxChar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `int`.

```c
extern int ttfGetMaxChar ( ttf_t * font )
```

**Native result:** `int`.

**Call shape [`ttfGetMaxChar`](../document.lm2#L102448):**

```lm2
document\pdf\pdfio\ttfGetMaxChar(input_font)
```

**C implementation:** [ttf.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-672)

Source: [ttf.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-95) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:95 (pdfio: ttfGetMaxChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-95) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)


<a id="method-capi_80748c972ef52cd0"></a>
## `ttfGetMinChar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `int`.

```c
extern int ttfGetMinChar ( ttf_t * font )
```

**Native result:** `int`.

**Call shape [`ttfGetMinChar`](../document.lm2#L102453):**

```lm2
document\pdf\pdfio\ttfGetMinChar(input_font)
```

**C implementation:** [ttf.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-683)

Source: [ttf.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-96) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:96 (pdfio: ttfGetMinChar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-96) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)


<a id="method-capi_2dc6f4ffcce21db2"></a>
## `ttfGetNumFonts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `size_t`.

```c
extern size_t ttfGetNumFonts ( ttf_t * font )
```

**Native result:** `size_t`.

**Call shape [`ttfGetNumFonts`](../document.lm2#L102476):**

```lm2
document\pdf\pdfio\ttfGetNumFonts(input_font)
```

<a id="worked-capi_2dc6f4ffcce21db2"></a>
**LMX example · `ttfGetNumFonts`**

Compare the result of `ttfGetNumFonts` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\pdf\pdfio\ttfGetNumFonts(font)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [ttf.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-694)

Source: [ttf.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-97) · [LMX adapter: document.lm2:102471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102471)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:97 (pdfio: ttfGetNumFonts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-97) · [LMX adapter: document.lm2:102471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102471)


<a id="method-capi_0fc0d18ddc682644"></a>
## `ttfGetPostScriptName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |

**LMX result type:** `const: @char`.

```c
extern const char * ttfGetPostScriptName ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetPostScriptName`](../document.lm2#L102410):**

```lm2
document\pdf\pdfio\ttfGetPostScriptName(input_font)
```

**C implementation:** [ttf.c:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-705)

Source: [ttf.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-98) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395) · [ttf.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:98 (pdfio: ttfGetPostScriptName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-98) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)


<a id="method-capi_5e93d65b5c61f2d6"></a>
## `ttfGetStretch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `ttf_stretch_t`.

```c
extern ttf_stretch_t ttfGetStretch ( ttf_t * font )
```

**Native result:** `ttf_stretch_t`.

**Call shape [`ttfGetStretch`](../document.lm2#L102485):**

```lm2
document\pdf\pdfio\ttfGetStretch(input_font)
```

**C implementation:** [ttf.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-717)

Source: [ttf.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-99) · [LMX adapter: document.lm2:102480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:99 (pdfio: ttfGetStretch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-99) · [LMX adapter: document.lm2:102480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102480)


<a id="method-capi_59d3d98e69266d4c"></a>
## `ttfGetStyle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `ttf_style_t`.

```c
extern ttf_style_t ttfGetStyle ( ttf_t * font )
```

**Native result:** `ttf_style_t`.

**Call shape [`ttfGetStyle`](../document.lm2#L102494):**

```lm2
document\pdf\pdfio\ttfGetStyle(input_font)
```

**C implementation:** [ttf.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-728)

Source: [ttf.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-100) · [LMX adapter: document.lm2:102489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102489)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:100 (pdfio: ttfGetStyle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-100) · [LMX adapter: document.lm2:102489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102489)


<a id="method-capi_fe09e61d9d12d481"></a>
## `ttfGetVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `const: @char`.

```c
extern const char * ttfGetVersion ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetVersion`](../document.lm2#L102415):**

```lm2
document\pdf\pdfio\ttfGetVersion(input_font)
```

<a id="worked-capi_fe09e61d9d12d481"></a>
**LMX example · `ttfGetVersion`**

Save the address returned by `ttfGetVersion` and check it before accessing the data.

```lm2
const: @char: address := document\pdf\pdfio\ttfGetVersion(font)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [ttf.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-739)

Source: [ttf.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-101) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:101 (pdfio: ttfGetVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-101) · [LMX adapter: document.lm2:102395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102395)


<a id="method-capi_58213007a1871420"></a>
## `ttfGetWeight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `ttf_weight_t`.

```c
extern ttf_weight_t ttfGetWeight ( ttf_t * font )
```

**Native result:** `ttf_weight_t`.

**Call shape [`ttfGetWeight`](../document.lm2#L102503):**

```lm2
document\pdf\pdfio\ttfGetWeight(input_font)
```

**C implementation:** [ttf.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-750)

Source: [ttf.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-103) · [LMX adapter: document.lm2:102498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102498)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:103 (pdfio: ttfGetWeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-103) · [LMX adapter: document.lm2:102498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102498)


<a id="method-capi_50a773a03e338300"></a>
## `ttfGetWidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |
| `ch` | `int` | [in] Unicode character |

**LMX result type:** `int`.

```c
extern int ttfGetWidth ( ttf_t * font , int ch )
```

**Native result:** `int`.

**Call shape [`ttfGetWidth`](../document.lm2#L101870):**

```lm2
document\pdf\pdfio\ttfGetWidth(input_font input_ch)
```

**C implementation:** [ttf.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-761)

Source: [ttf.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-102) · [LMX adapter: document.lm2:101863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101863) · [ttf.c:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-762) · [ttf.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-761)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:102 (pdfio: ttfGetWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-102) · [LMX adapter: document.lm2:101863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-101863)


<a id="method-capi_46f241ec40a24c41"></a>
## `ttfGetXHeight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `int`.

```c
extern int ttfGetXHeight ( ttf_t * font )
```

**Native result:** `int`.

**Call shape [`ttfGetXHeight`](../document.lm2#L102458):**

```lm2
document\pdf\pdfio\ttfGetXHeight(input_font)
```

**C implementation:** [ttf.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-785)

Source: [ttf.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-104) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:104 (pdfio: ttfGetXHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-104) · [LMX adapter: document.lm2:102428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102428)


<a id="method-capi_977f09f213b685a7"></a>
## `ttfIsFixedPitch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `native_bool`.

```c
extern bool ttfIsFixedPitch ( ttf_t * font )
```

**Native result:** `bool`.

**Call shape [`ttfIsFixedPitch`](../document.lm2#L102467):**

```lm2
document\pdf\pdfio\ttfIsFixedPitch(input_font)
```

**C implementation:** [ttf.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-796)

Source: [ttf.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-105) · [LMX adapter: document.lm2:102462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102462)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [C source: ttf.h:105 (pdfio: ttfIsFixedPitch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.h&lang=en#line-105) · [LMX adapter: document.lm2:102462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-102462)
