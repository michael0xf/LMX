# pdf_extra:pdfio — method reference

Pinned source version: `1.6.6`. License: Apache-2.0 with optional exceptions; embedded MD5 Zlib-style and SHA-256 BSD-3-Clause notices; CC0-1.0 ICC data.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_1b3155b96ef3418e"></a>
## `pdfioArrayAppendArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `@pdfio_array_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC
```

Functions...

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendArray`](../document.lm2#L102126):**

```lm2
document\pdf\pdfio\pdfioArrayAppendArray(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-25)

Source: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132) · [pdfio-array.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L26) · [pdfio-array.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L27)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)


<a id="method-capi_a3a65ca1df58d5a9"></a>
## `pdfioArrayAppendBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `const_uchar_ptr` | [in] Value |
| `valuelen` | `size_t` | [in] Length of value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendBinary`](../document.lm2#L100232):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBinary(input_a input_value input_valuelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-49)

Source: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133) · [pdfio-array.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L50) · [pdfio-array.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L51) · [pdfio-array.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)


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

**Call shape [`pdfioArrayAppendBoolean`](../document.lm2#L100256):**

```lm2
document\pdf\pdfio\pdfioArrayAppendBoolean(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-87)

Source: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134) · [pdfio-array.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L88) · [pdfio-array.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)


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

**Call shape [`pdfioArrayAppendDate`](../document.lm2#L100407):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDate(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-111)

Source: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135) · [pdfio-array.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L112) · [pdfio-array.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)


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

**Call shape [`pdfioArrayAppendDict`](../document.lm2#L100268):**

```lm2
document\pdf\pdfio\pdfioArrayAppendDict(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-135)

Source: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136) · [pdfio-array.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L136) · [pdfio-array.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L137)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)


<a id="method-capi_13175d3256cdc4bb"></a>
## `pdfioArrayAppendName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `const_char_ptr` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendName`](../document.lm2#L100212):**

```lm2
document\pdf\pdfio\pdfioArrayAppendName(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-159)

Source: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137) · [pdfio-array.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L160) · [pdfio-array.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)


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

**Call shape [`pdfioArrayAppendNumber`](../document.lm2#L100244):**

```lm2
document\pdf\pdfio\pdfioArrayAppendNumber(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-183)

Source: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138) · [pdfio-array.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L184) · [pdfio-array.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)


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

**Call shape [`pdfioArrayAppendObj`](../document.lm2#L100280):**

```lm2
document\pdf\pdfio\pdfioArrayAppendObj(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-207)

Source: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139) · [pdfio-array.c:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L208) · [pdfio-array.c:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)


<a id="method-capi_d88155222432ef01"></a>
## `pdfioArrayAppendString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `value` | `const_char_ptr` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioArrayAppendString`](../document.lm2#L100218):**

```lm2
document\pdf\pdfio\pdfioArrayAppendString(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-232)

Source: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140) · [pdfio-array.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L233) · [pdfio-array.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayAppendString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)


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

**Call shape [`pdfioArrayCopy`](../document.lm2#L100976):**

```lm2
document\pdf\pdfio\pdfioArrayCopy(input_pdf input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-256)

Source: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141) · [pdfio-array.c:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L257) · [pdfio-array.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L256)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)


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

**Call shape [`pdfioArrayCreate`](../document.lm2#L102204):**

```lm2
document\pdf\pdfio\pdfioArrayCreate(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-301)

Source: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)


<a id="method-capi_6a19a7e1fd01e939"></a>
## `pdfioArrayCreateColorFromICCObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `icc_object` | `@pdfio_obj_t` | [in] ICC profile object |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC
```

Functions...

Color array functions...

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromICCObj`](../document.lm2#L101047):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(input_pdf input_icc_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-200)

Source: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65) · [pdfio-content.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L202) · [pdfio-content.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromICCObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)


<a id="method-capi_0cc06e5fcf141931"></a>
## `pdfioArrayCreateColorFromMatrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `num_colors` | `size_t` | [in] Number of colors (1 or 3) |
| `gamma` | `double` | [in] Gamma value |
| `matrix` | `const_double_array_3_by_3_parameter` | [in] XYZ transform |
| `white_point` | `const_double_array_3_parameter` | [in] White point |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromMatrix`](../document.lm2#L101130):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(input_pdf input_num_colors input_gamma input_matrix input_white_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-227)

Source: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66) · [pdfio-content.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L230) · [pdfio-content.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L231) · [pdfio-content.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L229) · [pdfio-content.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L228) · [pdfio-content.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)


<a id="method-capi_d8c292ef14facb46"></a>
## `pdfioArrayCreateColorFromPalette`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `num_colors` | `size_t` | [in] Number of colors |
| `colors` | `const_uchar_ptr` | [in] RGB values for colors |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioArrayCreateColorFromPalette`](../document.lm2#L101112):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPalette(input_pdf input_num_colors input_colors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-313)

Source: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67) · [pdfio-content.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L316) · [pdfio-content.c:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L315) · [pdfio-content.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromPalette](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)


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

**Call shape [`pdfioArrayCreateColorFromPrimaries`](../document.lm2#L101160):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(input_pdf input_num_colors input_gamma input_wx input_wy input_rx input_ry input_gx input_gy input_bx input_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-343)

Source: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68) · [pdfio-content.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L353) · [pdfio-content.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L354) · [pdfio-content.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L346) · [pdfio-content.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L351) · [pdfio-content.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L352) · [pdfio-content.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L345) · [pdfio-content.c:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L344) · [pdfio-content.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L349) · [pdfio-content.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L350) · [pdfio-content.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L347) · [pdfio-content.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L348)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromPrimaries](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)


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

**Call shape [`pdfioArrayCreateColorFromStandard`](../document.lm2#L101174):**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromStandard(input_pdf input_num_colors input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-419)

Source: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69) · [pdfio-content.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L422) · [pdfio-content.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L421) · [pdfio-content.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayCreateColorFromStandard](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)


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

**Call shape [`pdfioArrayGetArray`](../document.lm2#L100292):**

```lm2
document\pdf\pdfio\pdfioArrayGetArray(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-406)

Source: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143) · [pdfio-array.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L406) · [pdfio-array.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L407)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)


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

**Call shape [`pdfioArrayGetBinary`](../document.lm2#L100395):**

```lm2
document\pdf\pdfio\pdfioArrayGetBinary(input_a input_n input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-421)

Source: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144) · [pdfio-array.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L422) · [pdfio-array.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L424) · [pdfio-array.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L423)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)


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

**Call shape [`pdfioArrayGetBoolean`](../document.lm2#L100331):**

```lm2
document\pdf\pdfio\pdfioArrayGetBoolean(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-455)

Source: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145) · [pdfio-array.c:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L455) · [pdfio-array.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L456)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)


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

**Call shape [`pdfioArrayGetDate`](../document.lm2#L100381):**

```lm2
document\pdf\pdfio\pdfioArrayGetDate(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-470)

Source: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146) · [pdfio-array.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L470) · [pdfio-array.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L471)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)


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

**Call shape [`pdfioArrayGetDict`](../document.lm2#L100359):**

```lm2
document\pdf\pdfio\pdfioArrayGetDict(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-485)

Source: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147) · [pdfio-array.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L485) · [pdfio-array.c:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L486)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)


<a id="method-capi_b42190da4c35685d"></a>
## `pdfioArrayGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioArrayGetName`](../document.lm2#L100303):**

```lm2
document\pdf\pdfio\pdfioArrayGetName(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-500)

Source: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148) · [pdfio-array.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L500) · [pdfio-array.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L501)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)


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

**Call shape [`pdfioArrayGetNumber`](../document.lm2#L100320):**

```lm2
document\pdf\pdfio\pdfioArrayGetNumber(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-515)

Source: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149) · [pdfio-array.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L515) · [pdfio-array.c:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)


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

**Call shape [`pdfioArrayGetObj`](../document.lm2#L100370):**

```lm2
document\pdf\pdfio\pdfioArrayGetObj(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-530)

Source: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150) · [pdfio-array.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L530) · [pdfio-array.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L531)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)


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

**Call shape [`pdfioArrayGetSize`](../document.lm2#L102114):**

```lm2
document\pdf\pdfio\pdfioArrayGetSize(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-545)

Source: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetSize](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)


<a id="method-capi_ad8f8df992374a2f"></a>
## `pdfioArrayGetString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@pdfio_array_t` | [in] Array |
| `n` | `size_t` | [in] Index |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioArrayGetString`](../document.lm2#L100309):**

```lm2
document\pdf\pdfio\pdfioArrayGetString(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-580)

Source: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152) · [pdfio-array.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L580) · [pdfio-array.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L581)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)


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

**Call shape [`pdfioArrayGetType`](../document.lm2#L100348):**

```lm2
document\pdf\pdfio\pdfioArrayGetType(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-595)

Source: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153) · [pdfio-array.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L595) · [pdfio-array.c:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L596)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)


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

**Call shape [`pdfioArrayRemove`](../document.lm2#L100337):**

```lm2
document\pdf\pdfio\pdfioArrayRemove(input_a input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-array.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-array.c&lang=en#line-675)

Source: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154) · [pdfio-array.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L675) · [pdfio-array.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-array.c#L676)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioArrayRemove](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)


<a id="method-capi_fe05d65dab9bdebe"></a>
## `pdfioContentBeginMarked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `tag` | `const_char_ptr` | [in] Tag name of marked content |
| `dict` | `@pdfio_dict_t` | [in] Dictionary of parameters or `NULL` if none |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

PDF content drawing functions...

**Native result:** `bool`.

**Call shape [`pdfioContentBeginMarked`](../document.lm2#L101321):**

```lm2
document\pdf\pdfio\pdfioContentBeginMarked(input_st input_tag input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-484)

Source: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72) · [pdfio-content.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L487) · [pdfio-content.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L485) · [pdfio-content.c:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L486)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentBeginMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)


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

**Call shape [`pdfioContentClip`](../document.lm2#L101717):**

```lm2
document\pdf\pdfio\pdfioContentClip(input_st input_even_odd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-529)

Source: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73) · [pdfio-content.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L531) · [pdfio-content.c:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L530)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentClip](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)


<a id="method-capi_f804db2d77f5232a"></a>
## `pdfioContentDrawImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const_char_ptr` | [in] Image name |
| `x` | `double` | [in] X offset of image |
| `y` | `double` | [in] Y offset of image |
| `w` | `double` | [in] Width of image |
| `h` | `double` | [in] Height of image |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentDrawImage`](../document.lm2#L101306):**

```lm2
document\pdf\pdfio\pdfioContentDrawImage(input_st input_name input_x input_y input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-545)

Source: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74) · [pdfio-content.c:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L551) · [pdfio-content.c:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L547) · [pdfio-content.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L546) · [pdfio-content.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L550) · [pdfio-content.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L548) · [pdfio-content.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentDrawImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)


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

**Call shape [`pdfioContentEndMarked`](../document.lm2#L102360):**

```lm2
document\pdf\pdfio\pdfioContentEndMarked(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-567)

Source: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75) · [pdfio-content.c:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L568)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentEndMarked](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)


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

**Call shape [`pdfioContentFill`](../document.lm2#L101723):**

```lm2
document\pdf\pdfio\pdfioContentFill(input_st input_even_odd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-579)

Source: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76) · [pdfio-content.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L581) · [pdfio-content.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L580)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentFill](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)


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

**Call shape [`pdfioContentFillAndStroke`](../document.lm2#L101729):**

```lm2
document\pdf\pdfio\pdfioContentFillAndStroke(input_st input_even_odd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-592)

Source: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77) · [pdfio-content.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L594) · [pdfio-content.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L593)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentFillAndStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)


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

**Call shape [`pdfioContentMatrixConcat`](../document.lm2#L101797):**

```lm2
document\pdf\pdfio\pdfioContentMatrixConcat(input_st input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-606)

Source: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78) · [pdfio-content.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L608) · [pdfio-content.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L607)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixConcat](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)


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

**Call shape [`pdfioContentMatrixRotate`](../document.lm2#L101347):**

```lm2
document\pdf\pdfio\pdfioContentMatrixRotate(input_st input_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-619)

Source: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79) · [pdfio-content.c:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L621) · [pdfio-content.c:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L620)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixRotate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)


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

**Call shape [`pdfioContentMatrixScale`](../document.lm2#L101473):**

```lm2
document\pdf\pdfio\pdfioContentMatrixScale(input_st input_sx input_sy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-638)

Source: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80) · [pdfio-content.c:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L639) · [pdfio-content.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L640) · [pdfio-content.c:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixScale](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)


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

**Call shape [`pdfioContentMatrixTranslate`](../document.lm2#L101486):**

```lm2
document\pdf\pdfio\pdfioContentMatrixTranslate(input_st input_tx input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-652)

Source: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81) · [pdfio-content.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L653) · [pdfio-content.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L654) · [pdfio-content.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L655)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentMatrixTranslate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)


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

**Call shape [`pdfioContentPathClose`](../document.lm2#L102365):**

```lm2
document\pdf\pdfio\pdfioContentPathClose(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-666)

Source: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82) · [pdfio-content.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L667)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)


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

**Call shape [`pdfioContentPathCurve`](../document.lm2#L101675):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve(input_st input_x1 input_y1 input_x2 input_y2 input_x3 input_y3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-678)

Source: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83) · [pdfio-content.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L679) · [pdfio-content.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L680) · [pdfio-content.c:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L682) · [pdfio-content.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L684) · [pdfio-content.c:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L681) · [pdfio-content.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L683) · [pdfio-content.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L685)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathCurve](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)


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

**Call shape [`pdfioContentPathCurve13`](../document.lm2#L101619):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve13(input_st input_x1 input_y1 input_x3 input_y3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-696)

Source: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84) · [pdfio-content.c:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L697) · [pdfio-content.c:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L698) · [pdfio-content.c:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L700) · [pdfio-content.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L699) · [pdfio-content.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L701)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathCurve13](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)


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

**Call shape [`pdfioContentPathCurve23`](../document.lm2#L101636):**

```lm2
document\pdf\pdfio\pdfioContentPathCurve23(input_st input_x2 input_y2 input_x3 input_y3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-712)

Source: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85) · [pdfio-content.c:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L713) · [pdfio-content.c:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L714) · [pdfio-content.c:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L716) · [pdfio-content.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L715) · [pdfio-content.c:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L717)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathCurve23](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)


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

**Call shape [`pdfioContentPathEnd`](../document.lm2#L102370):**

```lm2
document\pdf\pdfio\pdfioContentPathEnd(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-730)

Source: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)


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

**Call shape [`pdfioContentPathLineTo`](../document.lm2#L101513):**

```lm2
document\pdf\pdfio\pdfioContentPathLineTo(input_st input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-741)

Source: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87) · [pdfio-content.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L742) · [pdfio-content.c:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L743) · [pdfio-content.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L744)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathLineTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)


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

**Call shape [`pdfioContentPathMoveTo`](../document.lm2#L101520):**

```lm2
document\pdf\pdfio\pdfioContentPathMoveTo(input_st input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-755)

Source: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88) · [pdfio-content.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L756) · [pdfio-content.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L757) · [pdfio-content.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L758)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)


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

**Call shape [`pdfioContentPathRect`](../document.lm2#L101653):**

```lm2
document\pdf\pdfio\pdfioContentPathRect(input_st input_x input_y input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-769)

Source: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89) · [pdfio-content.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L774) · [pdfio-content.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L770) · [pdfio-content.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L773) · [pdfio-content.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L771) · [pdfio-content.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L772)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentPathRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)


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

**Call shape [`pdfioContentRestore`](../document.lm2#L102375):**

```lm2
document\pdf\pdfio\pdfioContentRestore(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-785)

Source: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90) · [pdfio-content.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentRestore](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)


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

**Call shape [`pdfioContentSave`](../document.lm2#L102380):**

```lm2
document\pdf\pdfio\pdfioContentSave(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-797)

Source: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSave](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)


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

**Call shape [`pdfioContentSetDashPattern`](../document.lm2#L101536):**

```lm2
document\pdf\pdfio\pdfioContentSetDashPattern(input_st input_phase input_on input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-811)

Source: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92) · [pdfio-content.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L815) · [pdfio-content.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L814) · [pdfio-content.c:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L813) · [pdfio-content.c:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L812)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetDashPattern](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)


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

**Call shape [`pdfioContentSetFillColorDeviceCMYK`](../document.lm2#L101593):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-831)

Source: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93) · [pdfio-content.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L833) · [pdfio-content.c:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L836) · [pdfio-content.c:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L834) · [pdfio-content.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L832) · [pdfio-content.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L835)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)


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

**Call shape [`pdfioContentSetFillColorDeviceGray`](../document.lm2#L101369):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(input_st input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-847)

Source: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94) · [pdfio-content.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L849) · [pdfio-content.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L848)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)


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

**Call shape [`pdfioContentSetFillColorDeviceRGB`](../document.lm2#L101551):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(input_st input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-860)

Source: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95) · [pdfio-content.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L864) · [pdfio-content.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L863) · [pdfio-content.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L862) · [pdfio-content.c:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)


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

**Call shape [`pdfioContentSetFillColorGray`](../document.lm2#L101375):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorGray(input_st input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-875)

Source: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96) · [pdfio-content.c:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L877) · [pdfio-content.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L876)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)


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

**Call shape [`pdfioContentSetFillColorRGB`](../document.lm2#L101559):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorRGB(input_st input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-888)

Source: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97) · [pdfio-content.c:892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L892) · [pdfio-content.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L891) · [pdfio-content.c:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L890) · [pdfio-content.c:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L889)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)


<a id="method-capi_14e2a08904d3f6f9"></a>
## `pdfioContentSetFillColorSpace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const_char_ptr` | [in] Color space name |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetFillColorSpace`](../document.lm2#L101255):**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorSpace(input_st input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-903)

Source: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98) · [pdfio-content.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L905) · [pdfio-content.c:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L904)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFillColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)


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

**Call shape [`pdfioContentSetFlatness`](../document.lm2#L101358):**

```lm2
document\pdf\pdfio\pdfioContentSetFlatness(input_st input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-916)

Source: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99) · [pdfio-content.c:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L918) · [pdfio-content.c:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L917)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetFlatness](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)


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

**Call shape [`pdfioContentSetLineCap`](../document.lm2#L101773):**

```lm2
document\pdf\pdfio\pdfioContentSetLineCap(input_st input_lc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-929)

Source: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100) · [pdfio-content.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L931) · [pdfio-content.c:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L930)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetLineCap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)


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

**Call shape [`pdfioContentSetLineJoin`](../document.lm2#L101785):**

```lm2
document\pdf\pdfio\pdfioContentSetLineJoin(input_st input_lj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-942)

Source: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101) · [pdfio-content.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L944) · [pdfio-content.c:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L943)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetLineJoin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)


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

**Call shape [`pdfioContentSetLineWidth`](../document.lm2#L101459):**

```lm2
document\pdf\pdfio\pdfioContentSetLineWidth(input_st input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-955)

Source: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102) · [pdfio-content.c:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L956) · [pdfio-content.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetLineWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)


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

**Call shape [`pdfioContentSetMiterLimit`](../document.lm2#L101409):**

```lm2
document\pdf\pdfio\pdfioContentSetMiterLimit(input_st input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-968)

Source: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103) · [pdfio-content.c:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L970) · [pdfio-content.c:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L969)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetMiterLimit](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)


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

**Call shape [`pdfioContentSetStrokeColorDeviceCMYK`](../document.lm2#L101602):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(input_st input_c input_m input_y input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-981)

Source: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104) · [pdfio-content.c:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L983) · [pdfio-content.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L986) · [pdfio-content.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L984) · [pdfio-content.c:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L982) · [pdfio-content.c:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L985)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorDeviceCMYK](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)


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

**Call shape [`pdfioContentSetStrokeColorDeviceGray`](../document.lm2#L101381):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(input_st input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-997)

Source: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105) · [pdfio-content.c:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L999) · [pdfio-content.c:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L998)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorDeviceGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)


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

**Call shape [`pdfioContentSetStrokeColorDeviceRGB`](../document.lm2#L101567):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(input_st input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1010)

Source: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106) · [pdfio-content.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1014) · [pdfio-content.c:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1013) · [pdfio-content.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1012) · [pdfio-content.c:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1011)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorDeviceRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)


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

**Call shape [`pdfioContentSetStrokeColorGray`](../document.lm2#L101387):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorGray(input_st input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1025)

Source: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107) · [pdfio-content.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1027) · [pdfio-content.c:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1026)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorGray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)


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

**Call shape [`pdfioContentSetStrokeColorRGB`](../document.lm2#L101575):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorRGB(input_st input_r input_g input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1038)

Source: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108) · [pdfio-content.c:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1042) · [pdfio-content.c:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1041) · [pdfio-content.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1040) · [pdfio-content.c:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1039)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorRGB](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)


<a id="method-capi_fe6fac3cc55937cb"></a>
## `pdfioContentSetStrokeColorSpace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const_char_ptr` | [in] Color space name |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetStrokeColorSpace`](../document.lm2#L101261):**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorSpace(input_st input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1053)

Source: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109) · [pdfio-content.c:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1055) · [pdfio-content.c:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1054)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetStrokeColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)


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

**Call shape [`pdfioContentSetTextCharacterSpacing`](../document.lm2#L101442):**

```lm2
document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(input_st input_spacing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1066)

Source: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110) · [pdfio-content.c:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1068) · [pdfio-content.c:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1067)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextCharacterSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)


<a id="method-capi_03b7d4f811c0fc36"></a>
## `pdfioContentSetTextFont`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `name` | `const_char_ptr` | [in] Font name |
| `size` | `double` | [in] Font size |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentSetTextFont`](../document.lm2#L101286):**

```lm2
document\pdf\pdfio\pdfioContentSetTextFont(input_st input_name input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1079)

Source: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111) · [pdfio-content.c:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1081) · [pdfio-content.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1082) · [pdfio-content.c:1080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1080)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)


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

**Call shape [`pdfioContentSetTextLeading`](../document.lm2#L101398):**

```lm2
document\pdf\pdfio\pdfioContentSetTextLeading(input_st input_leading)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1093)

Source: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112) · [pdfio-content.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1095) · [pdfio-content.c:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1094)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextLeading](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)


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

**Call shape [`pdfioContentSetTextMatrix`](../document.lm2#L101803):**

```lm2
document\pdf\pdfio\pdfioContentSetTextMatrix(input_st input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1106)

Source: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113) · [pdfio-content.c:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1108) · [pdfio-content.c:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1107)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextMatrix](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)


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

**Call shape [`pdfioContentSetTextRenderingMode`](../document.lm2#L101815):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRenderingMode(input_st input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1119)

Source: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114) · [pdfio-content.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1121) · [pdfio-content.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextRenderingMode](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)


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

**Call shape [`pdfioContentSetTextRise`](../document.lm2#L101431):**

```lm2
document\pdf\pdfio\pdfioContentSetTextRise(input_st input_rise)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1132)

Source: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115) · [pdfio-content.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1134) · [pdfio-content.c:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextRise](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)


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

**Call shape [`pdfioContentSetTextWordSpacing`](../document.lm2#L101448):**

```lm2
document\pdf\pdfio\pdfioContentSetTextWordSpacing(input_st input_spacing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1145)

Source: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116) · [pdfio-content.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1147) · [pdfio-content.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextWordSpacing](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)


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

**Call shape [`pdfioContentSetTextXScaling`](../document.lm2#L101420):**

```lm2
document\pdf\pdfio\pdfioContentSetTextXScaling(input_st input_percent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1158)

Source: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117) · [pdfio-content.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1160) · [pdfio-content.c:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentSetTextXScaling](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)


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

**Call shape [`pdfioContentStroke`](../document.lm2#L102385):**

```lm2
document\pdf\pdfio\pdfioContentStroke(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1171)

Source: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentStroke](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)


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

**Call shape [`pdfioContentTextBegin`](../document.lm2#L102390):**

```lm2
document\pdf\pdfio\pdfioContentTextBegin(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1182)

Source: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119) · [pdfio-content.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextBegin](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)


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

**Call shape [`pdfioContentTextEnd`](../document.lm2#L102395):**

```lm2
document\pdf\pdfio\pdfioContentTextEnd(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1194)

Source: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextEnd](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)


<a id="method-capi_7c49212f4010fba2"></a>
## `pdfioContentTextMeasure`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@pdfio_obj_t` | [in] Font object created by @link pdfioFileCreateFontObjFromFile@ |
| `s` | `const_char_ptr` | [in] UTF-8 string |
| `size` | `double` | [in] Font size/height |

**LMX result type:** `double`.

```c
extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioContentTextMeasure`](../document.lm2#L101205):**

```lm2
document\pdf\pdfio\pdfioContentTextMeasure(input_font input_s input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1211)

Source: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121) · [pdfio-content.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1212) · [pdfio-content.c:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1213) · [pdfio-content.c:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1214)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextMeasure](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)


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

**Call shape [`pdfioContentTextMoveLine`](../document.lm2#L101493):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveLine(input_st input_tx input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1339)

Source: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122) · [pdfio-content.c:1340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1340) · [pdfio-content.c:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1341) · [pdfio-content.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1342)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextMoveLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)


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

**Call shape [`pdfioContentTextMoveTo`](../document.lm2#L101500):**

```lm2
document\pdf\pdfio\pdfioContentTextMoveTo(input_st input_tx input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1353)

Source: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123) · [pdfio-content.c:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1354) · [pdfio-content.c:1355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1355) · [pdfio-content.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1356)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextMoveTo](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)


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

**Call shape [`pdfioContentTextNewLine`](../document.lm2#L102400):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLine(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1369)

Source: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124) · [pdfio-content.c:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1370)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNewLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)


<a id="method-capi_239f77af6a6b69bf"></a>
## `pdfioContentTextNewLineShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `ws` | `double` | [in] Word spacing or `0.0` for none |
| `cs` | `double` | [in] Character spacing or `0.0` for none |
| `unicode` | `native_bool` | [in] Unicode text? |
| `s` | `const_char_ptr` | [in] String to show |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextNewLineShow`](../document.lm2#L101693):**

```lm2
document\pdf\pdfio\pdfioContentTextNewLineShow(input_st input_ws input_cs input_unicode input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1402)

Source: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125) · [pdfio-content.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1405) · [pdfio-content.c:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1407) · [pdfio-content.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1403) · [pdfio-content.c:1406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1406) · [pdfio-content.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1404)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNewLineShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)


<a id="method-capi_5b95c2427c2d51dc"></a>
## `pdfioContentTextNewLineShowf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `ws` | `double` | [in] Word spacing or `0.0` for none |
| `cs` | `double` | [in] Character spacing or `0.0` for none |
| `unicode` | `native_bool` | [in] Unicode text? |
| `format` | `const_char_ptr` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioContentTextNewLineShowf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-content.c:1452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1452)

Source: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126) · [pdfio-content.c:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1455) · [pdfio-content.c:1457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1457) · [pdfio-content.c:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1453) · [pdfio-content.c:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1456) · [pdfio-content.c:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1458) · [pdfio-content.c:1454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1454)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNewLineShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)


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

**Call shape [`pdfioContentTextNextLine`](../document.lm2#L102405):**

```lm2
document\pdf\pdfio\pdfioContentTextNextLine(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1383)

Source: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127) · [pdfio-content.c:1384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1384)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextNextLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)


<a id="method-capi_56b6686b30dd04be"></a>
## `pdfioContentTextShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `unicode` | `native_bool` | [in] Unicode text? |
| `s` | `const_char_ptr` | [in] String to show |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextShow`](../document.lm2#L101743):**

```lm2
document\pdf\pdfio\pdfioContentTextShow(input_st input_unicode input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1483)

Source: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128) · [pdfio-content.c:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1486) · [pdfio-content.c:1484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1484) · [pdfio-content.c:1485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1485)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextShow](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)


<a id="method-capi_55c177b6b7717180"></a>
## `pdfioContentTextShowJustified`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `unicode` | `native_bool` | [in] Unicode text? |
| `num_fragments` | `size_t` | [in] Number of text fragments |
| `offsets` | `const_double_ptr` | [in] Text offsets before fragments |
| `fragments` | `const_char_ptr_const_ptr` | [in] Text fragments |

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioContentTextShowJustified`](../document.lm2#L101761):**

```lm2
document\pdf\pdfio\pdfioContentTextShowJustified(input_st input_unicode input_num_fragments input_offsets input_fragments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1549)

Source: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130) · [pdfio-content.c:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1554) · [pdfio-content.c:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1552) · [pdfio-content.c:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1553) · [pdfio-content.c:1550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1550) · [pdfio-content.c:1551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1551)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextShowJustified](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)


<a id="method-capi_65eedb18d8721ca4"></a>
## `pdfioContentTextShowf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `unicode` | `native_bool` | [in] Unicode text? |
| `format` | `const_char_ptr` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioContentTextShowf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-content.c:1512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1512)

Source: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129) · [pdfio-content.c:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1515) · [pdfio-content.c:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1513) · [pdfio-content.c:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1514) · [pdfio-content.c:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioContentTextShowf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)


<a id="method-capi_dcea4bff082ebb68"></a>
## `pdfioDictClear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictClear`](../document.lm2#L100458):**

```lm2
document\pdf\pdfio\pdfioDictClear(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-28)

Source: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156) · [pdfio-dict.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L28) · [pdfio-dict.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L29)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictClear](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)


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

**Call shape [`pdfioDictCopy`](../document.lm2#L100999):**

```lm2
document\pdf\pdfio\pdfioDictCopy(input_pdf input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-71)

Source: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157) · [pdfio-dict.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L72) · [pdfio-dict.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)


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

**Call shape [`pdfioDictCreate`](../document.lm2#L102218):**

```lm2
document\pdf\pdfio\pdfioDictCreate(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-157)

Source: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)


<a id="method-capi_5311a9a5e732262c"></a>
## `pdfioDictGetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `@pdfio_array_t`.

```c
extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape [`pdfioDictGetArray`](../document.lm2#L100492):**

```lm2
document\pdf\pdfio\pdfioDictGetArray(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-267)

Source: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159) · [pdfio-dict.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L267) · [pdfio-dict.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L268)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)


<a id="method-capi_ff0235f42d6affb6"></a>
## `pdfioDictGetBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `length` | `@size_t` | [out] Length of value |

**LMX result type:** `@uchar`.

```c
extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Call shape [`pdfioDictGetBinary`](../document.lm2#L100696):**

```lm2
document\pdf\pdfio\pdfioDictGetBinary(input_dict input_key input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-285)

Source: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160) · [pdfio-dict.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L285) · [pdfio-dict.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L286) · [pdfio-dict.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L287)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)


<a id="method-capi_9e68e57ff023da41"></a>
## `pdfioDictGetBoolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictGetBoolean`](../document.lm2#L100464):**

```lm2
document\pdf\pdfio\pdfioDictGetBoolean(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-318)

Source: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161) · [pdfio-dict.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L318) · [pdfio-dict.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L319)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)


<a id="method-capi_a413c6aa81077318"></a>
## `pdfioDictGetDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `time_t`.

```c
extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape [`pdfioDictGetDate`](../document.lm2#L100514):**

```lm2
document\pdf\pdfio\pdfioDictGetDate(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-336)

Source: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162) · [pdfio-dict.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L336) · [pdfio-dict.c:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L337)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)


<a id="method-capi_2e2523a00a02bf11"></a>
## `pdfioDictGetDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `@pdfio_dict_t`.

```c
extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape [`pdfioDictGetDict`](../document.lm2#L100419):**

```lm2
document\pdf\pdfio\pdfioDictGetDict(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-354)

Source: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163) · [pdfio-dict.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L354) · [pdfio-dict.c:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)


<a id="method-capi_7f28308c4830d8da"></a>
## `pdfioDictGetKey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `n` | `size_t` | [in] Pair index (`0`-based) |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioDictGetKey`](../document.lm2#L100735):**

```lm2
document\pdf\pdfio\pdfioDictGetKey(input_dict input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-395)

Source: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164) · [pdfio-dict.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L395) · [pdfio-dict.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetKey](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)


<a id="method-capi_33a23cff58521e3b"></a>
## `pdfioDictGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioDictGetName`](../document.lm2#L100430):**

```lm2
document\pdf\pdfio\pdfioDictGetName(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-407)

Source: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165) · [pdfio-dict.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L407) · [pdfio-dict.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)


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

**Call shape [`pdfioDictGetNumPairs`](../document.lm2#L102136):**

```lm2
document\pdf\pdfio\pdfioDictGetNumPairs(input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-427)

Source: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetNumPairs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)


<a id="method-capi_e689e203ad953e3d"></a>
## `pdfioDictGetNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `double`.

```c
extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape [`pdfioDictGetNumber`](../document.lm2#L100447):**

```lm2
document\pdf\pdfio\pdfioDictGetNumber(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-438)

Source: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167) · [pdfio-dict.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L438) · [pdfio-dict.c:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L439)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)


<a id="method-capi_8d1da5fc2af4030c"></a>
## `pdfioDictGetObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioDictGetObj`](../document.lm2#L100503):**

```lm2
document\pdf\pdfio\pdfioDictGetObj(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-456)

Source: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168) · [pdfio-dict.c:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L456) · [pdfio-dict.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L457)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)


<a id="method-capi_01ea15476b91ddce"></a>
## `pdfioDictGetRect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `rect` | `@pdfio_rect_t` | [in] Rectangle |

**LMX result type:** `@pdfio_rect_t`.

```c
extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_rect_t *`.

**Call shape [`pdfioDictGetRect`](../document.lm2#L100669):**

```lm2
document\pdf\pdfio\pdfioDictGetRect(input_dict input_key input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-474)

Source: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169) · [pdfio-dict.c:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L474) · [pdfio-dict.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L475) · [pdfio-dict.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L476)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)


<a id="method-capi_450b4d135b979dfd"></a>
## `pdfioDictGetString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioDictGetString`](../document.lm2#L100436):**

```lm2
document\pdf\pdfio\pdfioDictGetString(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-523)

Source: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170) · [pdfio-dict.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L523) · [pdfio-dict.c:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)


<a id="method-capi_9495b9dd0e11908c"></a>
## `pdfioDictGetType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `pdfio_valtype_t`.

```c
extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Call shape [`pdfioDictGetType`](../document.lm2#L100481):**

```lm2
document\pdf\pdfio\pdfioDictGetType(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-582)

Source: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171) · [pdfio-dict.c:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L582) · [pdfio-dict.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L583)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)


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

**Call shape [`pdfioDictIterateKeys`](../document.lm2#L100723):**

```lm2
document\pdf\pdfio\pdfioDictIterateKeys(input_dict input_cb input_cb_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-651)

Source: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172) · [pdfio-dict.c:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L653) · [pdfio-dict.c:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L654) · [pdfio-dict.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L652)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictIterateKeys](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)


<a id="method-capi_de0f585b6029b62d"></a>
## `pdfioDictSetArray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `@pdfio_array_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetArray`](../document.lm2#L100593):**

```lm2
document\pdf\pdfio\pdfioDictSetArray(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-744)

Source: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173) · [pdfio-dict.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L744) · [pdfio-dict.c:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L745) · [pdfio-dict.c:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L746)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)


<a id="method-capi_abd578f3f8cadc6d"></a>
## `pdfioDictSetBinary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `const_uchar_ptr` | [in] Value |
| `valuelen` | `size_t` | [in] Length of value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetBinary`](../document.lm2#L100551):**

```lm2
document\pdf\pdfio\pdfioDictSetBinary(input_dict input_key input_value input_valuelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-769)

Source: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174) · [pdfio-dict.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L770) · [pdfio-dict.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L771) · [pdfio-dict.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L772) · [pdfio-dict.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L773)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetBinary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)


<a id="method-capi_75c769e441c49f6c"></a>
## `pdfioDictSetBoolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `native_bool` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetBoolean`](../document.lm2#L100579):**

```lm2
document\pdf\pdfio\pdfioDictSetBoolean(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-806)

Source: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175) · [pdfio-dict.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L806) · [pdfio-dict.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L807) · [pdfio-dict.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L808)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetBoolean](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)


<a id="method-capi_e794d9a2ffe9cea6"></a>
## `pdfioDictSetDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `time_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetDate`](../document.lm2#L100710):**

```lm2
document\pdf\pdfio\pdfioDictSetDate(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-830)

Source: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176) · [pdfio-dict.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L830) · [pdfio-dict.c:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L831) · [pdfio-dict.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L832)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)


<a id="method-capi_dc5e5c51091c2976"></a>
## `pdfioDictSetDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `@pdfio_dict_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetDict`](../document.lm2#L100621):**

```lm2
document\pdf\pdfio\pdfioDictSetDict(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-854)

Source: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177) · [pdfio-dict.c:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L854) · [pdfio-dict.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L855) · [pdfio-dict.c:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)


<a id="method-capi_d6c7b222bb8f3fab"></a>
## `pdfioDictSetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `const_char_ptr` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetName`](../document.lm2#L100528):**

```lm2
document\pdf\pdfio\pdfioDictSetName(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-878)

Source: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178) · [pdfio-dict.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L878) · [pdfio-dict.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L879) · [pdfio-dict.c:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L880)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)


<a id="method-capi_33fedf66778837c9"></a>
## `pdfioDictSetNull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetNull`](../document.lm2#L100470):**

```lm2
document\pdf\pdfio\pdfioDictSetNull(input_dict input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-902)

Source: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179) · [pdfio-dict.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L902) · [pdfio-dict.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L903)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetNull](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)


<a id="method-capi_a592f32ef6534d33"></a>
## `pdfioDictSetNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `double` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetNumber`](../document.lm2#L100565):**

```lm2
document\pdf\pdfio\pdfioDictSetNumber(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-924)

Source: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180) · [pdfio-dict.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L924) · [pdfio-dict.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L925) · [pdfio-dict.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L926)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)


<a id="method-capi_cebb6605eb8c13ba"></a>
## `pdfioDictSetObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `@pdfio_obj_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetObj`](../document.lm2#L100635):**

```lm2
document\pdf\pdfio\pdfioDictSetObj(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-948)

Source: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181) · [pdfio-dict.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L948) · [pdfio-dict.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L949) · [pdfio-dict.c:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L950)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)


<a id="method-capi_6091de99c0c3604e"></a>
## `pdfioDictSetRect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `@pdfio_rect_t` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetRect`](../document.lm2#L100682):**

```lm2
document\pdf\pdfio\pdfioDictSetRect(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-973)

Source: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182) · [pdfio-dict.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L973) · [pdfio-dict.c:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L974) · [pdfio-dict.c:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L975)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetRect](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)


<a id="method-capi_0ca0e8a64b666478"></a>
## `pdfioDictSetString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `value` | `const_char_ptr` | [in] Value |

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioDictSetString`](../document.lm2#L100535):**

```lm2
document\pdf\pdfio\pdfioDictSetString(input_dict input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-dict.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1002)

Source: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183) · [pdfio-dict.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1002) · [pdfio-dict.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1003) · [pdfio-dict.c:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1004)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetString](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)


<a id="method-capi_7ded590aebc08b0b"></a>
## `pdfioDictSetStringf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Dictionary |
| `key` | `const_char_ptr` | [in] Key |
| `format` | `const_char_ptr` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioDictSetStringf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-dict.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-dict.c&lang=en#line-1026)

Source: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184) · [pdfio-dict.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1027) · [pdfio-dict.c:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1029) · [pdfio-dict.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1028) · [pdfio-dict.c:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-dict.c#L1030)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioDictSetStringf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)


<a id="method-capi_7079aad292a6be4e"></a>
## `pdfioFileAddOutputIntent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `subtype` | `const_char_ptr` | [in] Intent subtype (standard) |
| `condition` | `const_char_ptr` | [in] Condition name or `NULL` for none |
| `cond_id` | `const_char_ptr` | [in] Identifier such as registration name or `NULL` for none |
| `reg_name` | `const_char_ptr` | [in] Registry URL or `NULL` for none |
| `info` | `const_char_ptr` | [in] Description or `NULL` for none |
| `profile` | `@pdfio_obj_t` | [in] ICC profile object or `NULL` for none |

```c
extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC
```

Resource helpers...

**Native result:** `void`.

**Call shape [`pdfioFileAddOutputIntent`](../document.lm2#L100837):**

```lm2
document\pdf\pdfio\pdfioFileAddOutputIntent(input_pdf input_subtype input_condition input_cond_id input_reg_name input_info input_profile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1606)

Source: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133) · [pdfio-content.c:1610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1610) · [pdfio-content.c:1609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1609) · [pdfio-content.c:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1612) · [pdfio-content.c:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1607) · [pdfio-content.c:1613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1613) · [pdfio-content.c:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1611) · [pdfio-content.c:1608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1608)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileAddOutputIntent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)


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

**Call shape [`pdfioFileClose`](../document.lm2#L102195):**

```lm2
document\pdf\pdfio\pdfioFileClose(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-113)

Source: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)


<a id="method-capi_9bd08d6935a5b5fe"></a>
## `pdfioFileCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | [in] Filename |
| `version` | `const_char_ptr` | [in] PDF version number or `NULL` for default (2.0) |
| `media_box` | `@pdfio_rect_t` | [in] Default MediaBox for pages |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox for pages |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileCreate`](../document.lm2#L100103):**

```lm2
document\pdf\pdfio\pdfioFileCreate(input_filename input_version input_media_box input_crop_box input_error_cb input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-224)

Source: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187) · [pdfio-file.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L228) · [pdfio-file.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L229) · [pdfio-file.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L230) · [pdfio-file.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L225) · [pdfio-file.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L227) · [pdfio-file.c:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L226)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)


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

**Call shape [`pdfioFileCreateArrayObj`](../document.lm2#L100987):**

```lm2
document\pdf\pdfio\pdfioFileCreateArrayObj(input_pdf input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-273)

Source: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188) · [pdfio-file.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L275) · [pdfio-file.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L274)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateArrayObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)


<a id="method-capi_8970ad8773ffa630"></a>
## `pdfioFileCreateFontObjFromBase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `name` | `const_char_ptr` | [in] Font name |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateFontObjFromBase`](../document.lm2#L100747):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromBase(input_pdf input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1708)

Source: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134) · [pdfio-content.c:1710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1710) · [pdfio-content.c:1709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1709)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateFontObjFromBase](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)


<a id="method-capi_62d9dbc86026d62f"></a>
## `pdfioFileCreateFontObjFromData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `data` | `const_void_ptr` | [in] Font data in memory |
| `datasize` | `size_t` | [in] Size of font in memory |
| `unicode` | `native_bool` | [in] Force Unicode |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateFontObjFromData`](../document.lm2#L100934):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromData(input_pdf input_data input_datasize input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1768)

Source: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135) · [pdfio-content.c:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1770) · [pdfio-content.c:1771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1771) · [pdfio-content.c:1769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1769) · [pdfio-content.c:1772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1772)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateFontObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)


<a id="method-capi_541b7818418f4d20"></a>
## `pdfioFileCreateFontObjFromFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `filename` | `const_char_ptr` | [in] Filename |
| `unicode` | `native_bool` | [in] Force Unicode |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateFontObjFromFile`](../document.lm2#L100864):**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromFile(input_pdf input_filename input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1843)

Source: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136) · [pdfio-content.c:1845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1845) · [pdfio-content.c:1844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1844) · [pdfio-content.c:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1846)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateFontObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)


<a id="method-capi_9660ffe5004b27a6"></a>
## `pdfioFileCreateICCObjFromData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `data` | `const_uchar_ptr` | [in] ICC profile buffer |
| `datalen` | `size_t` | [in] Length of ICC profile |
| `num_colors` | `size_t` | [in] Number of color components (1, 3, or 4) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateICCObjFromData`](../document.lm2#L100894):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromData(input_pdf input_data input_datalen input_num_colors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1927)

Source: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137) · [pdfio-content.c:1929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1929) · [pdfio-content.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1930) · [pdfio-content.c:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1931) · [pdfio-content.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1928)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateICCObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)


<a id="method-capi_732da73ede054eeb"></a>
## `pdfioFileCreateICCObjFromFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `filename` | `const_char_ptr` | [in] Filename |
| `num_colors` | `size_t` | [in] Number of color components (1, 3, or 4) |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateICCObjFromFile`](../document.lm2#L100878):**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromFile(input_pdf input_filename input_num_colors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-1981)

Source: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138) · [pdfio-content.c:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1983) · [pdfio-content.c:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1984) · [pdfio-content.c:1982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L1982)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateICCObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)


<a id="method-capi_bcd8ecace4475d34"></a>
## `pdfioFileCreateImageObjFromData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `data` | `const_uchar_ptr` | [in] Pointer to image data |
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

**Call shape [`pdfioFileCreateImageObjFromData`](../document.lm2#L100918):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromData(input_pdf input_data input_width input_height input_num_colors input_color_data input_alpha input_interpolate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2076)

Source: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139) · [pdfio-content.c:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2083) · [pdfio-content.c:2082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2082) · [pdfio-content.c:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2078) · [pdfio-content.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2080) · [pdfio-content.c:2084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2084) · [pdfio-content.c:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2081) · [pdfio-content.c:2077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2077) · [pdfio-content.c:2079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2079)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateImageObjFromData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)


<a id="method-capi_a680ea7c40fe031f"></a>
## `pdfioFileCreateImageObjFromFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `filename` | `const_char_ptr` | [in] Filename |
| `interpolate` | `native_bool` | [in] Interpolate image data? |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateImageObjFromFile`](../document.lm2#L100851):**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromFile(input_pdf input_filename input_interpolate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2141)

Source: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140) · [pdfio-content.c:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2143) · [pdfio-content.c:2144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2144) · [pdfio-content.c:2142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2142)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateImageObjFromFile](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)


<a id="method-capi_b0a89d4f8e4e2c25"></a>
## `pdfioFileCreateNameObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `name` | `const_char_ptr` | [in] Name value |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateNameObj`](../document.lm2#L100753):**

```lm2
document\pdf\pdfio\pdfioFileCreateNameObj(input_pdf input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-301)

Source: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189) · [pdfio-file.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L303) · [pdfio-file.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L302)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateNameObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)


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

**Call shape [`pdfioFileCreateNumberObj`](../document.lm2#L100946):**

```lm2
document\pdf\pdfio\pdfioFileCreateNumberObj(input_pdf input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-332)

Source: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190) · [pdfio-file.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L334) · [pdfio-file.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L333)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateNumberObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)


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

**Call shape [`pdfioFileCreateObj`](../document.lm2#L101010):**

```lm2
document\pdf\pdfio\pdfioFileCreateObj(input_pdf input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-355)

Source: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191) · [pdfio-file.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L357) · [pdfio-file.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L356)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)


<a id="method-capi_8bccf6e25ad6ec03"></a>
## `pdfioFileCreateOutput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_cb` | `pdfio_output_cb_t` | [in] Output callback function |
| `output_ctx` | `@` | [in] Output callback data |
| `version` | `const_char_ptr` | [in] PDF version number or `NULL` for default (2.0) |
| `media_box` | `@pdfio_rect_t` | [in] Default MediaBox for pages |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox for pages |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileCreateOutput`](../document.lm2#L100178):**

```lm2
document\pdf\pdfio\pdfioFileCreateOutput(input_output_cb input_output_ctx input_version input_media_box input_crop_box input_error_cb input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-493)

Source: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192) · [pdfio-file.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L498) · [pdfio-file.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L499) · [pdfio-file.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L500) · [pdfio-file.c:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L497) · [pdfio-file.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L494) · [pdfio-file.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L495) · [pdfio-file.c:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L496)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateOutput](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)


<a id="method-capi_74341e051cc26654"></a>
## `pdfioFileCreatePage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |

**LMX result type:** `@pdfio_stream_t`.

```c
extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

TODO: Add number, array, string, etc. versions of pdfioFileCreateObject?

**Native result:** `pdfio_stream_t *`.

**Call shape [`pdfioFileCreatePage`](../document.lm2#L101022):**

```lm2
document\pdf\pdfio\pdfioFileCreatePage(input_pdf input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-513)

Source: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194) · [pdfio-file.c:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L514) · [pdfio-file.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L513)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreatePage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)


<a id="method-capi_abf103b33629f376"></a>
## `pdfioFileCreateStringObj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `s` | `const_char_ptr` | [in] String |

**LMX result type:** `@pdfio_obj_t`.

```c
extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape [`pdfioFileCreateStringObj`](../document.lm2#L100775):**

```lm2
document\pdf\pdfio\pdfioFileCreateStringObj(input_pdf input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-592)

Source: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195) · [pdfio-file.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L593) · [pdfio-file.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L594)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateStringObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)


<a id="method-capi_dca4b105afdc5e09"></a>
## `pdfioFileCreateTemporary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | [in] Filename buffer |
| `bufsize` | `size_t` | [in] Size of filename buffer |
| `version` | `const_char_ptr` | [in] PDF version number or `NULL` for default (2.0) |
| `media_box` | `@pdfio_rect_t` | [in] Default MediaBox for pages |
| `crop_box` | `@pdfio_rect_t` | [in] Default CropBox for pages |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileCreateTemporary`](../document.lm2#L100200):**

```lm2
document\pdf\pdfio\pdfioFileCreateTemporary(input_buffer input_bufsize input_version input_media_box input_crop_box input_error_cb input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-645)

Source: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196) · [pdfio-file.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L646) · [pdfio-file.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L647) · [pdfio-file.c:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L650) · [pdfio-file.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L651) · [pdfio-file.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L652) · [pdfio-file.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L649) · [pdfio-file.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L648)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileCreateTemporary](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)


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

**Call shape [`pdfioFileFindObj`](../document.lm2#L101098):**

```lm2
document\pdf\pdfio\pdfioFileFindObj(input_pdf input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-770)

Source: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197) · [pdfio-file.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L772) · [pdfio-file.c:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L771)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileFindObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)


<a id="method-capi_a617f56ae03191bc"></a>
## `pdfioFileGetAuthor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetAuthor`](../document.lm2#L102146):**

```lm2
document\pdf\pdfio\pdfioFileGetAuthor(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-843)

Source: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)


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

**Call shape [`pdfioFileGetCatalog`](../document.lm2#L102223):**

```lm2
document\pdf\pdfio\pdfioFileGetCatalog(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-856)

Source: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetCatalog](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)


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

**Call shape [`pdfioFileGetCreationDate`](../document.lm2#L102246):**

```lm2
document\pdf\pdfio\pdfioFileGetCreationDate(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-867)

Source: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200) · [pdfio-file.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L868)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)


<a id="method-capi_0baacf83b9eef2e2"></a>
## `pdfioFileGetCreator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetCreator`](../document.lm2#L102151):**

```lm2
document\pdf\pdfio\pdfioFileGetCreator(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-879)

Source: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)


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

**Call shape [`pdfioFileGetID`](../document.lm2#L102209):**

```lm2
document\pdf\pdfio\pdfioFileGetID(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-890)

Source: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetID](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)


<a id="method-capi_191cf252350cbe23"></a>
## `pdfioFileGetKeywords`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetKeywords`](../document.lm2#L102156):**

```lm2
document\pdf\pdfio\pdfioFileGetKeywords(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-901)

Source: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)


<a id="method-capi_2a3154217aa0ede6"></a>
## `pdfioFileGetLanguage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetLanguage`](../document.lm2#L102161):**

```lm2
document\pdf\pdfio\pdfioFileGetLanguage(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-919)

Source: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)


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

**Call shape [`pdfioFileGetModificationDate`](../document.lm2#L102251):**

```lm2
document\pdf\pdfio\pdfioFileGetModificationDate(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-930)

Source: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205) · [pdfio-file.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L931)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)


<a id="method-capi_d2d1e65c257cc68b"></a>
## `pdfioFileGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetName`](../document.lm2#L102166):**

```lm2
document\pdf\pdfio\pdfioFileGetName(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-942)

Source: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)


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

**Call shape [`pdfioFileGetNumObjs`](../document.lm2#L102232):**

```lm2
document\pdf\pdfio\pdfioFileGetNumObjs(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-953)

Source: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207) · [pdfio-file.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L954)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetNumObjs](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)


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

**Call shape [`pdfioFileGetNumPages`](../document.lm2#L102237):**

```lm2
document\pdf\pdfio\pdfioFileGetNumPages(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-965)

Source: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetNumPages](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)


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

**Call shape [`pdfioFileGetObj`](../document.lm2#L101081):**

```lm2
document\pdf\pdfio\pdfioFileGetObj(input_pdf input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-976)

Source: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209) · [pdfio-file.c:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L977) · [pdfio-file.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L976)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetObj](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)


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

**Call shape [`pdfioFileGetPage`](../document.lm2#L101087):**

```lm2
document\pdf\pdfio\pdfioFileGetPage(input_pdf input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-991)

Source: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210) · [pdfio-file.c:992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L992) · [pdfio-file.c:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L991)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetPage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)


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

**Call shape [`pdfioFileGetPermissions`](../document.lm2#L101034):**

```lm2
document\pdf\pdfio\pdfioFileGetPermissions(input_pdf input_encryption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1009)

Source: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211) · [pdfio-file.c:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1011) · [pdfio-file.c:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1010)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)


<a id="method-capi_f7dd830c197fdd13"></a>
## `pdfioFileGetProducer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetProducer`](../document.lm2#L102171):**

```lm2
document\pdf\pdfio\pdfioFileGetProducer(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1035)

Source: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetProducer](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)


<a id="method-capi_bc819fc664b890e8"></a>
## `pdfioFileGetSubject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetSubject`](../document.lm2#L102176):**

```lm2
document\pdf\pdfio\pdfioFileGetSubject(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1046)

Source: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)


<a id="method-capi_5a1d4e5bcf60b5e4"></a>
## `pdfioFileGetTitle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | Open PDF document holding its object table, pages, metadata and file state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetTitle`](../document.lm2#L102181):**

```lm2
document\pdf\pdfio\pdfioFileGetTitle(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1057)

Source: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)


<a id="method-capi_091a2bb6edade493"></a>
## `pdfioFileGetVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioFileGetVersion`](../document.lm2#L102186):**

```lm2
document\pdf\pdfio\pdfioFileGetVersion(input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1068)

Source: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215) · [pdfio-file.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1069)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)


<a id="method-capi_1c0b0a11ed43c41b"></a>
## `pdfioFileOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | [in] Filename |
| `password_cb` | `pdfio_password_cb_t` | [in] Password callback or `NULL` for none |
| `password_data` | `@` | Application context passed to the password callback when opening an encrypted PDF. † |
| `error_cb` | `pdfio_error_cb_t` | [in] Error callback or `NULL` for default |
| `error_data` | `@` | [in] Error callback data, if any |

**LMX result type:** `@pdfio_file_t`.

```c
extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape [`pdfioFileOpen`](../document.lm2#L100121):**

```lm2
document\pdf\pdfio\pdfioFileOpen(input_filename input_password_cb input_password_data input_error_cb input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1113)

Source: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216) · [pdfio-file.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1118) · [pdfio-file.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1119) · [pdfio-file.c:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1114) · [pdfio-file.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1115)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileOpen](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)


<a id="method-capi_03fd6e027cc3f3d9"></a>
## `pdfioFileSetAuthor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const_char_ptr` | [in] Value |

```c
extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetAuthor`](../document.lm2#L100785):**

```lm2
document\pdf\pdfio\pdfioFileSetAuthor(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1262)

Source: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217) · [pdfio-file.c:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1262) · [pdfio-file.c:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1263)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetAuthor](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)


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

**Call shape [`pdfioFileSetCreationDate`](../document.lm2#L101185):**

```lm2
document\pdf\pdfio\pdfioFileSetCreationDate(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1275)

Source: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218) · [pdfio-file.c:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1276) · [pdfio-file.c:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1277)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetCreationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)


<a id="method-capi_f9f77c374fa85ccd"></a>
## `pdfioFileSetCreator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const_char_ptr` | [in] Value |

```c
extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetCreator`](../document.lm2#L100791):**

```lm2
document\pdf\pdfio\pdfioFileSetCreator(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1289)

Source: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219) · [pdfio-file.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1289) · [pdfio-file.c:1290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1290)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetCreator](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)


<a id="method-capi_568f9aab629f302c"></a>
## `pdfioFileSetKeywords`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const_char_ptr` | [in] Value |

```c
extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetKeywords`](../document.lm2#L100797):**

```lm2
document\pdf\pdfio\pdfioFileSetKeywords(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1302)

Source: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220) · [pdfio-file.c:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1303) · [pdfio-file.c:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetKeywords](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)


<a id="method-capi_f3d58a5d9e760e7e"></a>
## `pdfioFileSetLanguage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const_char_ptr` | [in] Value |

```c
extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetLanguage`](../document.lm2#L100803):**

```lm2
document\pdf\pdfio\pdfioFileSetLanguage(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1323)

Source: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221) · [pdfio-file.c:1324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1324) · [pdfio-file.c:1325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1325)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetLanguage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)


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

**Call shape [`pdfioFileSetModificationDate`](../document.lm2#L101191):**

```lm2
document\pdf\pdfio\pdfioFileSetModificationDate(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1336)

Source: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222) · [pdfio-file.c:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1337) · [pdfio-file.c:1338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1338)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetModificationDate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)


<a id="method-capi_c8fa7890f1fc5060"></a>
## `pdfioFileSetPermissions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `permissions` | `pdfio_permission_t` | [in] Use permissions |
| `encryption` | `pdfio_encryption_t` | [in] Type of encryption to use |
| `owner_password` | `const_char_ptr` | [in] Owner password, if any |
| `user_password` | `const_char_ptr` | [in] User password, if any |

**LMX result type:** `native_bool`.

```c
extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioFileSetPermissions`](../document.lm2#L100964):**

```lm2
document\pdf\pdfio\pdfioFileSetPermissions(input_pdf input_permissions input_encryption input_owner_password input_user_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1358)

Source: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223) · [pdfio-file.c:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1361) · [pdfio-file.c:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1362) · [pdfio-file.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1359) · [pdfio-file.c:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1360) · [pdfio-file.c:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1363)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetPermissions](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)


<a id="method-capi_a83dc8964710e454"></a>
## `pdfioFileSetSubject`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const_char_ptr` | [in] Value |

```c
extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetSubject`](../document.lm2#L100809):**

```lm2
document\pdf\pdfio\pdfioFileSetSubject(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1393)

Source: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224) · [pdfio-file.c:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1394) · [pdfio-file.c:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1395)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetSubject](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)


<a id="method-capi_e0d9dd90df18127f"></a>
## `pdfioFileSetTitle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `value` | `const_char_ptr` | [in] Value |

```c
extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape [`pdfioFileSetTitle`](../document.lm2#L100815):**

```lm2
document\pdf\pdfio\pdfioFileSetTitle(input_pdf input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-file.c:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-file.c&lang=en#line-1407)

Source: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225) · [pdfio-file.c:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1407) · [pdfio-file.c:1408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-file.c#L1408)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioFileSetTitle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)


<a id="method-capi_663a1ea8da87e7af"></a>
## `pdfioImageGetBytesPerLine`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | [in] Image object |

**LMX result type:** `size_t`.

```c
extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

Image object helpers...

**Native result:** `size_t`.

**Call shape [`pdfioImageGetBytesPerLine`](../document.lm2#L102322):**

```lm2
document\pdf\pdfio\pdfioImageGetBytesPerLine(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2221)

Source: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143) · [pdfio-content.c:2222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2222)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioImageGetBytesPerLine](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)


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

**Call shape [`pdfioImageGetHeight`](../document.lm2#L102280):**

```lm2
document\pdf\pdfio\pdfioImageGetHeight(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2293)

Source: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioImageGetHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)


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

**Call shape [`pdfioImageGetWidth`](../document.lm2#L102285):**

```lm2
document\pdf\pdfio\pdfioImageGetWidth(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2307)

Source: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioImageGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)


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

**Call shape [`pdfioObjClose`](../document.lm2#L102294):**

```lm2
document\pdf\pdfio\pdfioObjClose(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-19)

Source: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)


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

**Call shape [`pdfioObjCopy`](../document.lm2#L101058):**

```lm2
document\pdf\pdfio\pdfioObjCopy(input_pdf input_srcobj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-62)

Source: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228) · [pdfio-object.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L62) · [pdfio-object.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L63)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)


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

**Call shape [`pdfioObjCreateStream`](../document.lm2#L101229):**

```lm2
document\pdf\pdfio\pdfioObjCreateStream(input_obj input_compression)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-158)

Source: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229) · [pdfio-object.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L160) · [pdfio-object.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjCreateStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)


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

**Call shape [`pdfioObjGetArray`](../document.lm2#L102303):**

```lm2
document\pdf\pdfio\pdfioObjGetArray(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-252)

Source: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetArray](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)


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

**Call shape [`pdfioObjGetDict`](../document.lm2#L102312):**

```lm2
document\pdf\pdfio\pdfioObjGetDict(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-272)

Source: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetDict](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)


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

**Call shape [`pdfioObjGetGeneration`](../document.lm2#L102341):**

```lm2
document\pdf\pdfio\pdfioObjGetGeneration(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-303)

Source: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetGeneration](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)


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

**Call shape [`pdfioObjGetLength`](../document.lm2#L102327):**

```lm2
document\pdf\pdfio\pdfioObjGetLength(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-314)

Source: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetLength](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)


<a id="method-capi_53ab49c41b1c5ba9"></a>
## `pdfioObjGetName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioObjGetName`](../document.lm2#L102261):**

```lm2
document\pdf\pdfio\pdfioObjGetName(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-359)

Source: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)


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

**Call shape [`pdfioObjGetNumber`](../document.lm2#L102332):**

```lm2
document\pdf\pdfio\pdfioObjGetNumber(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-379)

Source: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetNumber](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)


<a id="method-capi_347c30898d7522d0"></a>
## `pdfioObjGetSubtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioObjGetSubtype`](../document.lm2#L102266):**

```lm2
document\pdf\pdfio\pdfioObjGetSubtype(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-403)

Source: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetSubtype](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)


<a id="method-capi_407e8f1f96cca2c1"></a>
## `pdfioObjGetType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@pdfio_obj_t` | Indirect PDF object carrying its object number, generation and stored value or stream. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape [`pdfioObjGetType`](../document.lm2#L102271):**

```lm2
document\pdf\pdfio\pdfioObjGetType(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-433)

Source: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjGetType](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)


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

**Call shape [`pdfioObjOpenStream`](../document.lm2#L101217):**

```lm2
document\pdf\pdfio\pdfioObjOpenStream(input_obj input_decode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-object.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-object.c&lang=en#line-562)

Source: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238) · [pdfio-object.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L563) · [pdfio-object.c:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-object.c#L562)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioObjOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)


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

**Call shape [`pdfioPageCopy`](../document.lm2#L101069):**

```lm2
document\pdf\pdfio\pdfioPageCopy(input_pdf input_srcpage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-page.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-25)

Source: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240) · [pdfio-page.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L25) · [pdfio-page.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L26)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageCopy](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)


<a id="method-capi_0636184d04090281"></a>
## `pdfioPageDictAddColorSpace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |
| `name` | `const_char_ptr` | [in] Color space name |
| `data` | `@pdfio_array_t` | [in] Color space array |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC
```

Page dictionary helpers...

**Native result:** `bool`.

**Call shape [`pdfioPageDictAddColorSpace`](../document.lm2#L100607):**

```lm2
document\pdf\pdfio\pdfioPageDictAddColorSpace(input_dict input_name input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2333)

Source: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148) · [pdfio-content.c:2336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2336) · [pdfio-content.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2334) · [pdfio-content.c:2335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageDictAddColorSpace](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)


<a id="method-capi_594e29f8a624b1d9"></a>
## `pdfioPageDictAddFont`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |
| `name` | `const_char_ptr` | [in] Font name; must not contain spaces |
| `obj` | `@pdfio_obj_t` | [in] Font object |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioPageDictAddFont`](../document.lm2#L100648):**

```lm2
document\pdf\pdfio\pdfioPageDictAddFont(input_dict input_name input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2379)

Source: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149) · [pdfio-content.c:2380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2380) · [pdfio-content.c:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2381) · [pdfio-content.c:2382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2382)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageDictAddFont](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)


<a id="method-capi_a7de139d690938e1"></a>
## `pdfioPageDictAddImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `@pdfio_dict_t` | [in] Page dictionary |
| `name` | `const_char_ptr` | [in] Image name |
| `obj` | `@pdfio_obj_t` | [in] Image object |

**LMX result type:** `native_bool`.

```c
extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioPageDictAddImage`](../document.lm2#L100655):**

```lm2
document\pdf\pdfio\pdfioPageDictAddImage(input_dict input_name input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-content.c:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-content.c&lang=en#line-2422)

Source: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150) · [pdfio-content.c:2423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2423) · [pdfio-content.c:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2424) · [pdfio-content.c:2425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-content.c#L2425)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageDictAddImage](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)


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

**Call shape [`pdfioPageGetNumStreams`](../document.lm2#L102350):**

```lm2
document\pdf\pdfio\pdfioPageGetNumStreams(input_page)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-page.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-141)

Source: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241) · [pdfio-page.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L142)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageGetNumStreams](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)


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

**Call shape [`pdfioPageOpenStream`](../document.lm2#L101243):**

```lm2
document\pdf\pdfio\pdfioPageOpenStream(input_page input_n input_decode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-page.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-page.c&lang=en#line-162)

Source: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242) · [pdfio-page.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L165) · [pdfio-page.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L164) · [pdfio-page.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-page.c#L163)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioPageOpenStream](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)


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

**Call shape [`pdfioStreamClose`](../document.lm2#L102410):**

```lm2
document\pdf\pdfio\pdfioStreamClose(input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-28)

Source: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamClose](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)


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

**Call shape [`pdfioStreamConsume`](../document.lm2#L101862):**

```lm2
document\pdf\pdfio\pdfioStreamConsume(input_st input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-347)

Source: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245) · [pdfio-stream.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L348) · [pdfio-stream.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L347)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamConsume](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)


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

**Call shape [`pdfioStreamGetToken`](../document.lm2#L101850):**

```lm2
document\pdf\pdfio\pdfioStreamGetToken(input_st input_buffer input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-395)

Source: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246) · [pdfio-stream.c:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L397) · [pdfio-stream.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L398) · [pdfio-stream.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamGetToken](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)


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

**Call shape [`pdfioStreamPeek`](../document.lm2#L101829):**

```lm2
document\pdf\pdfio\pdfioStreamPeek(input_st input_buffer input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-661)

Source: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247) · [pdfio-stream.c:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L662) · [pdfio-stream.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L663) · [pdfio-stream.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L661)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPeek](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)


<a id="method-capi_fe9c9099165e144e"></a>
## `pdfioStreamPrintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `format` | `const_char_ptr` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional arguments as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form `pdfioStreamPrintf`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-stream.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-712)

Source: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248) · [pdfio-stream.c:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L714) · [pdfio-stream.c:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L713) · [pdfio-stream.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L715)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPrintf](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)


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

**Call shape [`pdfioStreamPutChar`](../document.lm2#L101705):**

```lm2
document\pdf\pdfio\pdfioStreamPutChar(input_st input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-740)

Source: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249) · [pdfio-stream.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L741) · [pdfio-stream.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L740)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPutChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)


<a id="method-capi_be635a34b8fe5100"></a>
## `pdfioStreamPuts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `s` | `const_char_ptr` | [in] Literal string |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamPuts`](../document.lm2#L101272):**

```lm2
document\pdf\pdfio\pdfioStreamPuts(input_st input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-760)

Source: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250) · [pdfio-stream.c:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L761) · [pdfio-stream.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L760)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamPuts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)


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

**Call shape [`pdfioStreamRead`](../document.lm2#L101836):**

```lm2
document\pdf\pdfio\pdfioStreamRead(input_st input_buffer input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-780)

Source: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251) · [pdfio-stream.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L782) · [pdfio-stream.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L783) · [pdfio-stream.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L781)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamRead](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)


<a id="method-capi_b62dbe94266a35d7"></a>
## `pdfioStreamWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `st` | `@pdfio_stream_t` | [in] Stream |
| `buffer` | `const_void_ptr` | [in] Data to write |
| `bytes` | `size_t` | [in] Number of bytes to write |

**LMX result type:** `native_bool`.

```c
extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape [`pdfioStreamWrite`](../document.lm2#L101335):**

```lm2
document\pdf\pdfio\pdfioStreamWrite(input_st input_buffer input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-stream.c:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-stream.c&lang=en#line-846)

Source: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252) · [pdfio-stream.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L848) · [pdfio-stream.c:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L849) · [pdfio-stream.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-stream.c#L847)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStreamWrite](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)


<a id="method-capi_8f39231666704616"></a>
## `pdfioStringCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `s` | `const_char_ptr` | [in] Nul-terminated string |

**LMX result type:** `@char`.

```c
extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Call shape [`pdfioStringCreate`](../document.lm2#L100764):**

```lm2
document\pdf\pdfio\pdfioStringCreate(input_pdf input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pdfio-string.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-717)

Source: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254) · [pdfio-string.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L718) · [pdfio-string.c:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L719)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStringCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)


<a id="method-capi_c9bc6f4ed40c468d"></a>
## `pdfioStringCreatef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdf` | `@pdfio_file_t` | [in] PDF file |
| `format` | `const_char_ptr` | [in] `printf`-style format string |
| `varargs` | `[]lmx` | [in] Additional args as needed |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Call form `pdfioStringCreatef`:** variadic arguments require a finite typed specialization

**C implementation:** [pdfio-string.c:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fpdfio-string.c&lang=en#line-793)

Source: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255) · [pdfio-string.c:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L795) · [pdfio-string.c:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L794) · [pdfio-string.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/pdfio-string.c#L796)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: pdfioStringCreatef](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)


<a id="method-capi_7cc0b7c7aa248637"></a>
## `ttfCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | [in] Filename |
| `idx` | `size_t` | [in] Font number to create in collection (0-based) |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback or `NULL` to log to stderr |
| `err_data` | `@` | [in] Error callback data |

**LMX result type:** `@ttf_t`.

```c
extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

Functions...

**Native result:** `ttf_t *`.

**Call shape [`ttfCreate`](../document.lm2#L100138):**

```lm2
document\pdf\pdfio\ttfCreate(input_filename input_idx input_err_cb input_err_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-342)

Source: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83) · [ttf.c:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L344) · [ttf.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L345) · [ttf.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L342) · [ttf.c:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfCreate](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)


<a id="method-capi_ca483cd1b5c50341"></a>
## `ttfCreateData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | [in] Buffer |
| `data_size` | `size_t` | [in] Size of buffer in bytes |
| `idx` | `size_t` | [in] Font number to create in collection (0-based) |
| `err_cb` | `ttf_err_cb_t` | [in] Error callback or `NULL` to log to stderr |
| `err_data` | `@` | [in] Error callback data |

**LMX result type:** `@ttf_t`.

```c
extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Native result:** `ttf_t *`.

**Call shape [`ttfCreateData`](../document.lm2#L100156):**

```lm2
document\pdf\pdfio\ttfCreateData(input_data input_data_size input_idx input_err_cb input_err_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-390)

Source: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84) · [ttf.c:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L390) · [ttf.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L391) · [ttf.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L393) · [ttf.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L394) · [ttf.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L392)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfCreateData](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)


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

**Call shape [`ttfDelete`](../document.lm2#L102531):**

```lm2
document\pdf\pdfio\ttfDelete(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-415)

Source: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfDelete](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)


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

**Call shape [`ttfGetAscent`](../document.lm2#L102453):**

```lm2
document\pdf\pdfio\ttfGetAscent(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-452)

Source: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetAscent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)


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

**Call shape [`ttfGetBounds`](../document.lm2#L101914):**

```lm2
document\pdf\pdfio\ttfGetBounds(input_font input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-467)

Source: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87) · [ttf.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L468) · [ttf.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetBounds](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)


<a id="method-capi_76b2cc8cc8b4439f"></a>
## `ttfGetCMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |
| `num_cmap` | `@size_t` | [out] Number of entries in table |

**LMX result type:** `const_int_ptr`.

```c
extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )
```

**Native result:** `const int *`.

**Call shape [`ttfGetCMap`](../document.lm2#L101902):**

```lm2
document\pdf\pdfio\ttfGetCMap(input_font input_num_cmap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-504)

Source: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88) · [ttf.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L504) · [ttf.c:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetCMap](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)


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

**Call shape [`ttfGetCapHeight`](../document.lm2#L102458):**

```lm2
document\pdf\pdfio\ttfGetCapHeight(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-493)

Source: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetCapHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)


<a id="method-capi_913a7cbf7661a70c"></a>
## `ttfGetCopyright`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * ttfGetCopyright ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetCopyright`](../document.lm2#L102420):**

```lm2
document\pdf\pdfio\ttfGetCopyright(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-526)

Source: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetCopyright](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)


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

**Call shape [`ttfGetDescent`](../document.lm2#L102463):**

```lm2
document\pdf\pdfio\ttfGetDescent(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-537)

Source: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetDescent](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)


<a id="method-capi_486997861e5fab56"></a>
## `ttfGetExtents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |
| `size` | `float` | [in] Font size |
| `s` | `const_char_ptr` | [in] String |
| `extents` | `@ttf_rect_t` | [out] Extents of the string |

**LMX result type:** `@ttf_rect_t`.

```c
extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )
```

**Native result:** `ttf_rect_t *`.

**Call shape [`ttfGetExtents`](../document.lm2#L101878):**

```lm2
document\pdf\pdfio\ttfGetExtents(input_font input_size input_s input_extents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-554)

Source: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92) · [ttf.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L558) · [ttf.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L555) · [ttf.c:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L557) · [ttf.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L556)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetExtents](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)


<a id="method-capi_757474180b249c6d"></a>
## `ttfGetFamily`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * ttfGetFamily ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetFamily`](../document.lm2#L102425):**

```lm2
document\pdf\pdfio\ttfGetFamily(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-650)

Source: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetFamily](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)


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

**Call shape [`ttfGetItalicAngle`](../document.lm2#L102444):**

```lm2
document\pdf\pdfio\ttfGetItalicAngle(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-661)

Source: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetItalicAngle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)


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

**Call shape [`ttfGetMaxChar`](../document.lm2#L102468):**

```lm2
document\pdf\pdfio\ttfGetMaxChar(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-672)

Source: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetMaxChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)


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

**Call shape [`ttfGetMinChar`](../document.lm2#L102473):**

```lm2
document\pdf\pdfio\ttfGetMinChar(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-683)

Source: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetMinChar](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)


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

**Call shape [`ttfGetNumFonts`](../document.lm2#L102496):**

```lm2
document\pdf\pdfio\ttfGetNumFonts(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-694)

Source: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Typography](https://en.wikipedia.org/wiki/Typography) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetNumFonts](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)


<a id="method-capi_0fc0d18ddc682644"></a>
## `ttfGetPostScriptName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | [in] Font |

**LMX result type:** `const_char_ptr`.

```c
extern const char * ttfGetPostScriptName ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetPostScriptName`](../document.lm2#L102430):**

```lm2
document\pdf\pdfio\ttfGetPostScriptName(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-705)

Source: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98) · [ttf.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetPostScriptName](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)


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

**Call shape [`ttfGetStretch`](../document.lm2#L102505):**

```lm2
document\pdf\pdfio\ttfGetStretch(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-717)

Source: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetStretch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)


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

**Call shape [`ttfGetStyle`](../document.lm2#L102514):**

```lm2
document\pdf\pdfio\ttfGetStyle(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-728)

Source: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetStyle](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)


<a id="method-capi_fe09e61d9d12d481"></a>
## `ttfGetVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font` | `@ttf_t` | Loaded font object retaining its naming tables, glyph coverage, style and metric information. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * ttfGetVersion ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape [`ttfGetVersion`](../document.lm2#L102435):**

```lm2
document\pdf\pdfio\ttfGetVersion(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-739)

Source: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetVersion](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)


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

**Call shape [`ttfGetWeight`](../document.lm2#L102523):**

```lm2
document\pdf\pdfio\ttfGetWeight(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-750)

Source: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetWeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)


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

**Call shape [`ttfGetWidth`](../document.lm2#L101890):**

```lm2
document\pdf\pdfio\ttfGetWidth(input_font input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-761)

Source: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102) · [ttf.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L762) · [ttf.c:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pdfio/ttf.c#L761)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetWidth](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)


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

**Call shape [`ttfGetXHeight`](../document.lm2#L102478):**

```lm2
document\pdf\pdfio\ttfGetXHeight(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-785)

Source: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfGetXHeight](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)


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

**Call shape [`ttfIsFixedPitch`](../document.lm2#L102487):**

```lm2
document\pdf\pdfio\ttfIsFixedPitch(input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ttf.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpdfio%2Fttf.c&lang=en#line-796)

Source: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PDF](https://en.wikipedia.org/wiki/PDF) · [Repository: pdfio: ttfIsFixedPitch](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)
