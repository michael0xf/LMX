# pdf_extra:pdfio — method reference

Pinned source version: `1.6.6`. License: Apache-2.0 with optional exceptions; embedded MD5 Zlib-style and SHA-256 BSD-3-Clause notices; CC0-1.0 ICC data.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_1b3155b96ef3418e"></a>
## `pdfioArrayAppendArray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `pdfio_array_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendArray ( pdfio_array_t * a , pdfio_array_t * value ) _PDFIO_PUBLIC
```

Functions...

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendArray(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L128) · [pdfio.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L132)


<a id="method-capi_a3a65ca1df58d5a9"></a>
## `pdfioArrayAppendBinary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `const unsigned char *` | Parameter of the source C declaration. |
| `valuelen` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendBinary ( pdfio_array_t * a , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendBinary(a := input_a; value := input_value; valuelen := input_valuelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f12ec090c48c204c"></a>
## `pdfioArrayAppendBoolean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `bool` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendBoolean ( pdfio_array_t * a , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendBoolean(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49584214d88253d8"></a>
## `pdfioArrayAppendDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `time_t` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendDate ( pdfio_array_t * a , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendDate(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e09a975179ac17a8"></a>
## `pdfioArrayAppendDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendDict ( pdfio_array_t * a , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendDict(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13175d3256cdc4bb"></a>
## `pdfioArrayAppendName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendName ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendName(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e52d5a6fcb4db201"></a>
## `pdfioArrayAppendNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendNumber ( pdfio_array_t * a , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendNumber(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0659fad67cedef73"></a>
## `pdfioArrayAppendObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendObj ( pdfio_array_t * a , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendObj(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d88155222432ef01"></a>
## `pdfioArrayAppendString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayAppendString ( pdfio_array_t * a , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayAppendString(a := input_a; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b6df76da86683ba"></a>
## `pdfioArrayCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCopy ( pdfio_file_t * pdf , pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCopy(pdf := input_pdf; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:141](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a9d87dfcc2ecb2b"></a>
## `pdfioArrayCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCreate(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a19a7e1fd01e939"></a>
## `pdfioArrayCreateColorFromICCObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `icc_object` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromICCObj ( pdfio_file_t * pdf , pdfio_obj_t * icc_object ) _PDFIO_PUBLIC
```

Functions...

Color array functions...

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromICCObj(pdf := input_pdf; icc_object := input_icc_object)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:60](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L60) · [pdfio-content.h:65](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L65)


<a id="method-capi_0cc06e5fcf141931"></a>
## `pdfioArrayCreateColorFromMatrix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |
| `gamma` | `double` | Parameter of the source C declaration. |
| `matrix` | `const double [ 3 ] [ 3 ]` | Parameter of the source C declaration. |
| `white_point` | `const double [ 3 ]` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromMatrix ( pdfio_file_t * pdf , size_t num_colors , double gamma , const double matrix [ 3 ] [ 3 ] , const double white_point [ 3 ] ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromMatrix(pdf := input_pdf; num_colors := input_num_colors; gamma := input_gamma; matrix := input_matrix; white_point := input_white_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:66](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8c292ef14facb46"></a>
## `pdfioArrayCreateColorFromPalette`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |
| `colors` | `const unsigned char *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPalette ( pdfio_file_t * pdf , size_t num_colors , const unsigned char * colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPalette(pdf := input_pdf; num_colors := input_num_colors; colors := input_colors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:67](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0d0ef9dd3498f50"></a>
## `pdfioArrayCreateColorFromPrimaries`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |
| `gamma` | `double` | Parameter of the source C declaration. |
| `wx` | `double` | Parameter of the source C declaration. |
| `wy` | `double` | Parameter of the source C declaration. |
| `rx` | `double` | Parameter of the source C declaration. |
| `ry` | `double` | Parameter of the source C declaration. |
| `gx` | `double` | Parameter of the source C declaration. |
| `gy` | `double` | Parameter of the source C declaration. |
| `bx` | `double` | Parameter of the source C declaration. |
| `by` | `double` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromPrimaries ( pdfio_file_t * pdf , size_t num_colors , double gamma , double wx , double wy , double rx , double ry , double gx , double gy , double bx , double by ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromPrimaries(pdf := input_pdf; num_colors := input_num_colors; gamma := input_gamma; wx := input_wx; wy := input_wy; rx := input_rx; ry := input_ry; gx := input_gx; gy := input_gy; bx := input_bx; by := input_by)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:68](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b18764a8e7aae02e"></a>
## `pdfioArrayCreateColorFromStandard`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |
| `cs` | `pdfio_cs_t` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayCreateColorFromStandard ( pdfio_file_t * pdf , size_t num_colors , pdfio_cs_t cs )
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayCreateColorFromStandard(pdf := input_pdf; num_colors := input_num_colors; cs := input_cs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:69](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed3b6f95970ba498"></a>
## `pdfioArrayGetArray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioArrayGetArray ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetArray(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4c001a8b27eb874"></a>
## `pdfioArrayGetBinary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |
| `length` | `size_t *` | Parameter of the source C declaration. |

```c
extern unsigned char * pdfioArrayGetBinary ( pdfio_array_t * a , size_t n , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetBinary(a := input_a; n := input_n; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_855bfcc9408afd67"></a>
## `pdfioArrayGetBoolean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayGetBoolean ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetBoolean(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba3175cdd74c1cd2"></a>
## `pdfioArrayGetDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern time_t pdfioArrayGetDate ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetDate(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:146](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L146)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0013afe182a653e5"></a>
## `pdfioArrayGetDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_dict_t * pdfioArrayGetDict ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetDict(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b42190da4c35685d"></a>
## `pdfioArrayGetName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern const char * pdfioArrayGetName ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetName(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_644109ee9227e8f5"></a>
## `pdfioArrayGetNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern double pdfioArrayGetNumber ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetNumber(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a377cfc177162a5"></a>
## `pdfioArrayGetObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioArrayGetObj ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetObj(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_98004f45defe6c26"></a>
## `pdfioArrayGetSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioArrayGetSize ( pdfio_array_t * a ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetSize(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:151](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad8f8df992374a2f"></a>
## `pdfioArrayGetString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern const char * pdfioArrayGetString ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetString(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:152](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L152)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a762650a2955b6b"></a>
## `pdfioArrayGetType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_valtype_t pdfioArrayGetType ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayGetType(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:153](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d8fa98a07dbc8d8"></a>
## `pdfioArrayRemove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioArrayRemove ( pdfio_array_t * a , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioArrayRemove(a := input_a; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:154](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe05d65dab9bdebe"></a>
## `pdfioContentBeginMarked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `tag` | `const char *` | Parameter of the source C declaration. |
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentBeginMarked ( pdfio_stream_t * st , const char * tag , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

PDF content drawing functions...

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentBeginMarked(st := input_st; tag := input_tag; dict := input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:71](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L71) · [pdfio-content.h:72](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L72)


<a id="method-capi_736ccbbdc5748892"></a>
## `pdfioContentClip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `even_odd` | `bool` | Parameter of the source C declaration. |

```c
extern bool pdfioContentClip ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentClip(st := input_st; even_odd := input_even_odd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:73](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f804db2d77f5232a"></a>
## `pdfioContentDrawImage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |
| `w` | `double` | Parameter of the source C declaration. |
| `h` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentDrawImage ( pdfio_stream_t * st , const char * name , double x , double y , double w , double h ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentDrawImage(st := input_st; name := input_name; x := input_x; y := input_y; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:74](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2931cb3a9b38fa9b"></a>
## `pdfioContentEndMarked`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentEndMarked ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentEndMarked(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:75](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62290b2cd4956539"></a>
## `pdfioContentFill`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `even_odd` | `bool` | Parameter of the source C declaration. |

```c
extern bool pdfioContentFill ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentFill(st := input_st; even_odd := input_even_odd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:76](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a825eddf831991a"></a>
## `pdfioContentFillAndStroke`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `even_odd` | `bool` | Parameter of the source C declaration. |

```c
extern bool pdfioContentFillAndStroke ( pdfio_stream_t * st , bool even_odd ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentFillAndStroke(st := input_st; even_odd := input_even_odd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:77](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e76f9d4d5575d852"></a>
## `pdfioContentMatrixConcat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `m` | `pdfio_matrix_t` | Parameter of the source C declaration. |

```c
extern bool pdfioContentMatrixConcat ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentMatrixConcat(st := input_st; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:78](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2403ecd85f2ab93d"></a>
## `pdfioContentMatrixRotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `degrees` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentMatrixRotate ( pdfio_stream_t * st , double degrees ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentMatrixRotate(st := input_st; degrees := input_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a35cc59cd2011c96"></a>
## `pdfioContentMatrixScale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `sx` | `double` | Parameter of the source C declaration. |
| `sy` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentMatrixScale ( pdfio_stream_t * st , double sx , double sy ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentMatrixScale(st := input_st; sx := input_sx; sy := input_sy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:80](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3e2895601f52d91"></a>
## `pdfioContentMatrixTranslate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `tx` | `double` | Parameter of the source C declaration. |
| `ty` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentMatrixTranslate ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentMatrixTranslate(st := input_st; tx := input_tx; ty := input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:81](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b074edc7cba1d7b"></a>
## `pdfioContentPathClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathClose(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:82](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2400790a543ab6c5"></a>
## `pdfioContentPathCurve`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `x1` | `double` | Parameter of the source C declaration. |
| `y1` | `double` | Parameter of the source C declaration. |
| `x2` | `double` | Parameter of the source C declaration. |
| `y2` | `double` | Parameter of the source C declaration. |
| `x3` | `double` | Parameter of the source C declaration. |
| `y3` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathCurve ( pdfio_stream_t * st , double x1 , double y1 , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathCurve(st := input_st; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05c139fa17f813f9"></a>
## `pdfioContentPathCurve13`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `x1` | `double` | Parameter of the source C declaration. |
| `y1` | `double` | Parameter of the source C declaration. |
| `x3` | `double` | Parameter of the source C declaration. |
| `y3` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathCurve13 ( pdfio_stream_t * st , double x1 , double y1 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathCurve13(st := input_st; x1 := input_x1; y1 := input_y1; x3 := input_x3; y3 := input_y3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59db04057fa6c94d"></a>
## `pdfioContentPathCurve23`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `x2` | `double` | Parameter of the source C declaration. |
| `y2` | `double` | Parameter of the source C declaration. |
| `x3` | `double` | Parameter of the source C declaration. |
| `y3` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathCurve23 ( pdfio_stream_t * st , double x2 , double y2 , double x3 , double y3 ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathCurve23(st := input_st; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_142547a1f5f81c48"></a>
## `pdfioContentPathEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathEnd(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dc1da7d167950b7"></a>
## `pdfioContentPathLineTo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathLineTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathLineTo(st := input_st; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7151ed5598ab2762"></a>
## `pdfioContentPathMoveTo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathMoveTo ( pdfio_stream_t * st , double x , double y ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathMoveTo(st := input_st; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21145a614bd24101"></a>
## `pdfioContentPathRect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `x` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |
| `width` | `double` | Parameter of the source C declaration. |
| `height` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentPathRect ( pdfio_stream_t * st , double x , double y , double width , double height ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentPathRect(st := input_st; x := input_x; y := input_y; width := input_width; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b98461d5b6852b6d"></a>
## `pdfioContentRestore`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentRestore ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentRestore(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f83d7353c43eb0f"></a>
## `pdfioContentSave`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSave ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSave(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69971e4747beb8d0"></a>
## `pdfioContentSetDashPattern`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `phase` | `double` | Parameter of the source C declaration. |
| `on` | `double` | Parameter of the source C declaration. |
| `off` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetDashPattern ( pdfio_stream_t * st , double phase , double on , double off ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetDashPattern(st := input_st; phase := input_phase; on := input_on; off := input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f23cadd76c510abc"></a>
## `pdfioContentSetFillColorDeviceCMYK`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `m` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |
| `k` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFillColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceCMYK(st := input_st; c := input_c; m := input_m; y := input_y; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c45572c435e16bc"></a>
## `pdfioContentSetFillColorDeviceGray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFillColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceGray(st := input_st; g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0941b04df0008f97"></a>
## `pdfioContentSetFillColorDeviceRGB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `r` | `double` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFillColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorDeviceRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3617514c1a1f72d2"></a>
## `pdfioContentSetFillColorGray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFillColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorGray(st := input_st; g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fa5184ba3e03fa0"></a>
## `pdfioContentSetFillColorRGB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `r` | `double` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFillColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14e2a08904d3f6f9"></a>
## `pdfioContentSetFillColorSpace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFillColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFillColorSpace(st := input_st; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_717bc506cd33f850"></a>
## `pdfioContentSetFlatness`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `f` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetFlatness ( pdfio_stream_t * st , double f ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetFlatness(st := input_st; f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1aa5ddfe4ff2e85"></a>
## `pdfioContentSetLineCap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `lc` | `pdfio_linecap_t` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetLineCap ( pdfio_stream_t * st , pdfio_linecap_t lc ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetLineCap(st := input_st; lc := input_lc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71e76462834d4d55"></a>
## `pdfioContentSetLineJoin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `lj` | `pdfio_linejoin_t` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetLineJoin ( pdfio_stream_t * st , pdfio_linejoin_t lj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetLineJoin(st := input_st; lj := input_lj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb2a06a86ad24845"></a>
## `pdfioContentSetLineWidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `width` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetLineWidth ( pdfio_stream_t * st , double width ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetLineWidth(st := input_st; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dbd35187854ac98"></a>
## `pdfioContentSetMiterLimit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `limit` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetMiterLimit ( pdfio_stream_t * st , double limit ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetMiterLimit(st := input_st; limit := input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_326b2d5f095e7a9d"></a>
## `pdfioContentSetStrokeColorDeviceCMYK`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `m` | `double` | Parameter of the source C declaration. |
| `y` | `double` | Parameter of the source C declaration. |
| `k` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetStrokeColorDeviceCMYK ( pdfio_stream_t * st , double c , double m , double y , double k ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceCMYK(st := input_st; c := input_c; m := input_m; y := input_y; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8edeff5831e9d58b"></a>
## `pdfioContentSetStrokeColorDeviceGray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetStrokeColorDeviceGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceGray(st := input_st; g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_453b81892e90f9cf"></a>
## `pdfioContentSetStrokeColorDeviceRGB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `r` | `double` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetStrokeColorDeviceRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorDeviceRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:106](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8e84516cba91447b"></a>
## `pdfioContentSetStrokeColorGray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetStrokeColorGray ( pdfio_stream_t * st , double g ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorGray(st := input_st; g := input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:107](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4ab5b17c9b3613d"></a>
## `pdfioContentSetStrokeColorRGB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `r` | `double` | Parameter of the source C declaration. |
| `g` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetStrokeColorRGB ( pdfio_stream_t * st , double r , double g , double b ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorRGB(st := input_st; r := input_r; g := input_g; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:108](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L108)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe6fac3cc55937cb"></a>
## `pdfioContentSetStrokeColorSpace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetStrokeColorSpace ( pdfio_stream_t * st , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetStrokeColorSpace(st := input_st; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:109](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6401884f7c91839b"></a>
## `pdfioContentSetTextCharacterSpacing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `spacing` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextCharacterSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextCharacterSpacing(st := input_st; spacing := input_spacing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:110](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03b7d4f811c0fc36"></a>
## `pdfioContentSetTextFont`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `size` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextFont ( pdfio_stream_t * st , const char * name , double size ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextFont(st := input_st; name := input_name; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:111](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_29f7c0baad9d8d47"></a>
## `pdfioContentSetTextLeading`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `leading` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextLeading ( pdfio_stream_t * st , double leading ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextLeading(st := input_st; leading := input_leading)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:112](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4da7e77588c4850a"></a>
## `pdfioContentSetTextMatrix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `m` | `pdfio_matrix_t` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextMatrix ( pdfio_stream_t * st , pdfio_matrix_t m ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextMatrix(st := input_st; m := input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:113](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3f51cac8b6bee61d"></a>
## `pdfioContentSetTextRenderingMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `mode` | `pdfio_textrendering_t` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextRenderingMode ( pdfio_stream_t * st , pdfio_textrendering_t mode ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextRenderingMode(st := input_st; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:114](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50dd6ba19cf64f1c"></a>
## `pdfioContentSetTextRise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `rise` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextRise ( pdfio_stream_t * st , double rise ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextRise(st := input_st; rise := input_rise)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:115](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27099eb5337c6964"></a>
## `pdfioContentSetTextWordSpacing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `spacing` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextWordSpacing ( pdfio_stream_t * st , double spacing ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextWordSpacing(st := input_st; spacing := input_spacing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:116](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ba44347923507e0"></a>
## `pdfioContentSetTextXScaling`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `percent` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentSetTextXScaling ( pdfio_stream_t * st , double percent ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentSetTextXScaling(st := input_st; percent := input_percent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:117](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67d88a5d3f4d66eb"></a>
## `pdfioContentStroke`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentStroke ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentStroke(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:118](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bd3e56e483ff65c1"></a>
## `pdfioContentTextBegin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextBegin ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextBegin(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:119](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08756c8eda5dfd77"></a>
## `pdfioContentTextEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextEnd ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextEnd(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:120](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c49212f4010fba2"></a>
## `pdfioContentTextMeasure`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `pdfio_obj_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `size` | `double` | Parameter of the source C declaration. |

```c
extern double pdfioContentTextMeasure ( pdfio_obj_t * font , const char * s , double size ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextMeasure(font := input_font; s := input_s; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:121](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a9729c147729077"></a>
## `pdfioContentTextMoveLine`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `tx` | `double` | Parameter of the source C declaration. |
| `ty` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextMoveLine ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextMoveLine(st := input_st; tx := input_tx; ty := input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:122](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_103b6013ebcf958c"></a>
## `pdfioContentTextMoveTo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `tx` | `double` | Parameter of the source C declaration. |
| `ty` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextMoveTo ( pdfio_stream_t * st , double tx , double ty ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextMoveTo(st := input_st; tx := input_tx; ty := input_ty)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:123](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24b7490dcaf81833"></a>
## `pdfioContentTextNewLine`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextNewLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextNewLine(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:124](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_239f77af6a6b69bf"></a>
## `pdfioContentTextNewLineShow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `ws` | `double` | Parameter of the source C declaration. |
| `cs` | `double` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextNewLineShow ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextNewLineShow(st := input_st; ws := input_ws; cs := input_cs; unicode := input_unicode; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:125](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b95c2427c2d51dc"></a>
## `pdfioContentTextNewLineShowf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `ws` | `double` | Parameter of the source C declaration. |
| `cs` | `double` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern bool pdfioContentTextNewLineShowf ( pdfio_stream_t * st , double ws , double cs , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form:** variadic arguments require a finite typed specialization

Source: [pdfio-content.h:126](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75cd13b37193d279"></a>
## `pdfioContentTextNextLine`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextNextLine ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextNextLine(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:127](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56b6686b30dd04be"></a>
## `pdfioContentTextShow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextShow ( pdfio_stream_t * st , bool unicode , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextShow(st := input_st; unicode := input_unicode; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:128](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55c177b6b7717180"></a>
## `pdfioContentTextShowJustified`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |
| `num_fragments` | `size_t` | Parameter of the source C declaration. |
| `offsets` | `const double *` | Parameter of the source C declaration. |
| `fragments` | `const char * const *` | Parameter of the source C declaration. |

```c
extern bool pdfioContentTextShowJustified ( pdfio_stream_t * st , bool unicode , size_t num_fragments , const double * offsets , const char * const * fragments ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioContentTextShowJustified(st := input_st; unicode := input_unicode; num_fragments := input_num_fragments; offsets := input_offsets; fragments := input_fragments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:130](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_65eedb18d8721ca4"></a>
## `pdfioContentTextShowf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern bool pdfioContentTextShowf ( pdfio_stream_t * st , bool unicode , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form:** variadic arguments require a finite typed specialization

Source: [pdfio-content.h:129](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dcea4bff082ebb68"></a>
## `pdfioDictClear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictClear ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictClear(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:156](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28f401304fa125cf"></a>
## `pdfioDictCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern pdfio_dict_t * pdfioDictCopy ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictCopy(pdf := input_pdf; dict := input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:157](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5966116ce8840a5"></a>
## `pdfioDictCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern pdfio_dict_t * pdfioDictCreate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictCreate(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:158](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L158)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5311a9a5e732262c"></a>
## `pdfioDictGetArray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioDictGetArray ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetArray(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:159](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L159)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff0235f42d6affb6"></a>
## `pdfioDictGetBinary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t *` | Parameter of the source C declaration. |

```c
extern unsigned char * pdfioDictGetBinary ( pdfio_dict_t * dict , const char * key , size_t * length ) _PDFIO_PUBLIC
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetBinary(dict := input_dict; key := input_key; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:160](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L160)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9e68e57ff023da41"></a>
## `pdfioDictGetBoolean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictGetBoolean ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetBoolean(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:161](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a413c6aa81077318"></a>
## `pdfioDictGetDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern time_t pdfioDictGetDate ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetDate(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:162](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L162)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e2523a00a02bf11"></a>
## `pdfioDictGetDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_dict_t * pdfioDictGetDict ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetDict(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:163](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f28308c4830d8da"></a>
## `pdfioDictGetKey`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern const char * pdfioDictGetKey ( pdfio_dict_t * dict , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetKey(dict := input_dict; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:164](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L164)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33a23cff58521e3b"></a>
## `pdfioDictGetName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern const char * pdfioDictGetName ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetName(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:165](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L165)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a874837a6573db7"></a>
## `pdfioDictGetNumPairs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioDictGetNumPairs ( pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetNumPairs(dict := input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:166](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L166)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e689e203ad953e3d"></a>
## `pdfioDictGetNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern double pdfioDictGetNumber ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetNumber(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:167](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L167)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d1da5fc2af4030c"></a>
## `pdfioDictGetObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioDictGetObj ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetObj(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:168](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_01ea15476b91ddce"></a>
## `pdfioDictGetRect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `rect` | `pdfio_rect_t *` | Parameter of the source C declaration. |

```c
extern pdfio_rect_t * pdfioDictGetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * rect ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_rect_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetRect(dict := input_dict; key := input_key; rect := input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:169](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_450b4d135b979dfd"></a>
## `pdfioDictGetString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern const char * pdfioDictGetString ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetString(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:170](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9495b9dd0e11908c"></a>
## `pdfioDictGetType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_valtype_t pdfioDictGetType ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_valtype_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictGetType(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:171](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L171)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4de7bb3787b64e7"></a>
## `pdfioDictIterateKeys`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `cb` | `pdfio_dict_cb_t` | Parameter of the source C declaration. |
| `cb_data` | `void *` | Parameter of the source C declaration. |

```c
extern void pdfioDictIterateKeys ( pdfio_dict_t * dict , pdfio_dict_cb_t cb , void * cb_data ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictIterateKeys(dict := input_dict; cb := input_cb; cb_data := input_cb_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:172](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L172)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de0f585b6029b62d"></a>
## `pdfioDictSetArray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `pdfio_array_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetArray ( pdfio_dict_t * dict , const char * key , pdfio_array_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetArray(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:173](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L173)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abd578f3f8cadc6d"></a>
## `pdfioDictSetBinary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `const unsigned char *` | Parameter of the source C declaration. |
| `valuelen` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetBinary ( pdfio_dict_t * dict , const char * key , const unsigned char * value , size_t valuelen ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetBinary(dict := input_dict; key := input_key; value := input_value; valuelen := input_valuelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:174](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_75c769e441c49f6c"></a>
## `pdfioDictSetBoolean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `bool` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetBoolean ( pdfio_dict_t * dict , const char * key , bool value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetBoolean(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:175](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e794d9a2ffe9cea6"></a>
## `pdfioDictSetDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `time_t` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetDate ( pdfio_dict_t * dict , const char * key , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetDate(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:176](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L176)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc5e5c51091c2976"></a>
## `pdfioDictSetDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetDict ( pdfio_dict_t * dict , const char * key , pdfio_dict_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetDict(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:177](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L177)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6c7b222bb8f3fab"></a>
## `pdfioDictSetName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetName ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetName(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:178](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L178)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33fedf66778837c9"></a>
## `pdfioDictSetNull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetNull ( pdfio_dict_t * dict , const char * key ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetNull(dict := input_dict; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:179](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L179)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a592f32ef6534d33"></a>
## `pdfioDictSetNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `double` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetNumber ( pdfio_dict_t * dict , const char * key , double value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetNumber(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:180](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L180)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cebb6605eb8c13ba"></a>
## `pdfioDictSetObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetObj ( pdfio_dict_t * dict , const char * key , pdfio_obj_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetObj(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:181](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L181)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6091de99c0c3604e"></a>
## `pdfioDictSetRect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `pdfio_rect_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetRect ( pdfio_dict_t * dict , const char * key , pdfio_rect_t * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetRect(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:182](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L182)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ca0e8a64b666478"></a>
## `pdfioDictSetString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioDictSetString ( pdfio_dict_t * dict , const char * key , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioDictSetString(dict := input_dict; key := input_key; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:183](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L183)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ded590aebc08b0b"></a>
## `pdfioDictSetStringf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern bool pdfioDictSetStringf ( pdfio_dict_t * dict , const char * key , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form:** variadic arguments require a finite typed specialization

Source: [pdfio.h:184](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L184)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7079aad292a6be4e"></a>
## `pdfioFileAddOutputIntent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `subtype` | `const char *` | Parameter of the source C declaration. |
| `condition` | `const char *` | Parameter of the source C declaration. |
| `cond_id` | `const char *` | Parameter of the source C declaration. |
| `reg_name` | `const char *` | Parameter of the source C declaration. |
| `info` | `const char *` | Parameter of the source C declaration. |
| `profile` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern void pdfioFileAddOutputIntent ( pdfio_file_t * pdf , const char * subtype , const char * condition , const char * cond_id , const char * reg_name , const char * info , pdfio_obj_t * profile ) _PDFIO_PUBLIC
```

Resource helpers...

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileAddOutputIntent(pdf := input_pdf; subtype := input_subtype; condition := input_condition; cond_id := input_cond_id; reg_name := input_reg_name; info := input_info; profile := input_profile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:132](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L132) · [pdfio-content.h:133](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L133)


<a id="method-capi_8c7d83320cc8b4b1"></a>
## `pdfioFileClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioFileClose ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileClose(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:186](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L186)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bd08d6935a5b5fe"></a>
## `pdfioFileCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `version` | `const char *` | Parameter of the source C declaration. |
| `media_box` | `pdfio_rect_t *` | Parameter of the source C declaration. |
| `crop_box` | `pdfio_rect_t *` | Parameter of the source C declaration. |
| `error_cb` | `pdfio_error_cb_t` | Parameter of the source C declaration. |
| `error_data` | `void *` | Parameter of the source C declaration. |

```c
extern pdfio_file_t * pdfioFileCreate ( const char * filename , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreate(filename := input_filename; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:187](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L187)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83678cc67e2bdbe3"></a>
## `pdfioFileCreateArrayObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `array` | `pdfio_array_t *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateArrayObj ( pdfio_file_t * pdf , pdfio_array_t * array ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateArrayObj(pdf := input_pdf; array := input_array)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:188](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L188)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8970ad8773ffa630"></a>
## `pdfioFileCreateFontObjFromBase`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromBase ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromBase(pdf := input_pdf; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:134](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62d9dbc86026d62f"></a>
## `pdfioFileCreateFontObjFromData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `datasize` | `size_t` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromData ( pdfio_file_t * pdf , const void * data , size_t datasize , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromData(pdf := input_pdf; data := input_data; datasize := input_datasize; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:135](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_541b7818418f4d20"></a>
## `pdfioFileCreateFontObjFromFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `unicode` | `bool` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateFontObjFromFile ( pdfio_file_t * pdf , const char * filename , bool unicode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateFontObjFromFile(pdf := input_pdf; filename := input_filename; unicode := input_unicode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:136](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9660ffe5004b27a6"></a>
## `pdfioFileCreateICCObjFromData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `datalen` | `size_t` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t datalen , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromData(pdf := input_pdf; data := input_data; datalen := input_datalen; num_colors := input_num_colors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:137](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_732da73ede054eeb"></a>
## `pdfioFileCreateICCObjFromFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateICCObjFromFile ( pdfio_file_t * pdf , const char * filename , size_t num_colors ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateICCObjFromFile(pdf := input_pdf; filename := input_filename; num_colors := input_num_colors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:138](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L138)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bcd8ecace4475d34"></a>
## `pdfioFileCreateImageObjFromData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `width` | `size_t` | Parameter of the source C declaration. |
| `height` | `size_t` | Parameter of the source C declaration. |
| `num_colors` | `size_t` | Parameter of the source C declaration. |
| `color_data` | `pdfio_array_t *` | Parameter of the source C declaration. |
| `alpha` | `bool` | Parameter of the source C declaration. |
| `interpolate` | `bool` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromData ( pdfio_file_t * pdf , const unsigned char * data , size_t width , size_t height , size_t num_colors , pdfio_array_t * color_data , bool alpha , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromData(pdf := input_pdf; data := input_data; width := input_width; height := input_height; num_colors := input_num_colors; color_data := input_color_data; alpha := input_alpha; interpolate := input_interpolate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:139](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a680ea7c40fe031f"></a>
## `pdfioFileCreateImageObjFromFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `interpolate` | `bool` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateImageObjFromFile ( pdfio_file_t * pdf , const char * filename , bool interpolate ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateImageObjFromFile(pdf := input_pdf; filename := input_filename; interpolate := input_interpolate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:140](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0a89d4f8e4e2c25"></a>
## `pdfioFileCreateNameObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateNameObj ( pdfio_file_t * pdf , const char * name ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateNameObj(pdf := input_pdf; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:189](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L189)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_537d048bcaa53a6a"></a>
## `pdfioFileCreateNumberObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `number` | `double` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateNumberObj ( pdfio_file_t * pdf , double number ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateNumberObj(pdf := input_pdf; number := input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:190](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L190)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c92acc93ae015b4"></a>
## `pdfioFileCreateObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateObj ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateObj(pdf := input_pdf; dict := input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:191](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L191)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bccf6e25ad6ec03"></a>
## `pdfioFileCreateOutput`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output_cb` | `pdfio_output_cb_t` | Parameter of the source C declaration. |
| `output_ctx` | `void *` | Parameter of the source C declaration. |
| `version` | `const char *` | Parameter of the source C declaration. |
| `media_box` | `pdfio_rect_t *` | Parameter of the source C declaration. |
| `crop_box` | `pdfio_rect_t *` | Parameter of the source C declaration. |
| `error_cb` | `pdfio_error_cb_t` | Parameter of the source C declaration. |
| `error_data` | `void *` | Parameter of the source C declaration. |

```c
extern pdfio_file_t * pdfioFileCreateOutput ( pdfio_output_cb_t output_cb , void * output_ctx , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateOutput(output_cb := input_output_cb; output_ctx := input_output_ctx; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:192](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L192)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74341e051cc26654"></a>
## `pdfioFileCreatePage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |

```c
extern pdfio_stream_t * pdfioFileCreatePage ( pdfio_file_t * pdf , pdfio_dict_t * dict ) _PDFIO_PUBLIC
```

TODO: Add number, array, string, etc. versions of pdfioFileCreateObject?

**Native result:** `pdfio_stream_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreatePage(pdf := input_pdf; dict := input_dict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:193](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L193) · [pdfio.h:194](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L194)


<a id="method-capi_abf103b33629f376"></a>
## `pdfioFileCreateStringObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileCreateStringObj ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateStringObj(pdf := input_pdf; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:195](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dca4b105afdc5e09"></a>
## `pdfioFileCreateTemporary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `char *` | Parameter of the source C declaration. |
| `bufsize` | `size_t` | Parameter of the source C declaration. |
| `version` | `const char *` | Parameter of the source C declaration. |
| `media_box` | `pdfio_rect_t *` | Parameter of the source C declaration. |
| `crop_box` | `pdfio_rect_t *` | Parameter of the source C declaration. |
| `error_cb` | `pdfio_error_cb_t` | Parameter of the source C declaration. |
| `error_data` | `void *` | Parameter of the source C declaration. |

```c
extern pdfio_file_t * pdfioFileCreateTemporary ( char * buffer , size_t bufsize , const char * version , pdfio_rect_t * media_box , pdfio_rect_t * crop_box , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileCreateTemporary(buffer := input_buffer; bufsize := input_bufsize; version := input_version; media_box := input_media_box; crop_box := input_crop_box; error_cb := input_error_cb; error_data := input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:196](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e47e272a28ab7f2e"></a>
## `pdfioFileFindObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `number` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileFindObj ( pdfio_file_t * pdf , size_t number ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileFindObj(pdf := input_pdf; number := input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:197](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L197)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a617f56ae03191bc"></a>
## `pdfioFileGetAuthor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetAuthor ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetAuthor(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:198](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L198)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49b3974d4832d03a"></a>
## `pdfioFileGetCatalog`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern pdfio_dict_t * pdfioFileGetCatalog ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetCatalog(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:199](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L199)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dda0ee773c21930c"></a>
## `pdfioFileGetCreationDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern time_t pdfioFileGetCreationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetCreationDate(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:200](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0baacf83b9eef2e2"></a>
## `pdfioFileGetCreator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetCreator ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetCreator(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:201](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L201)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81edc6144a9d8934"></a>
## `pdfioFileGetID`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioFileGetID ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetID(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:202](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L202)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_191cf252350cbe23"></a>
## `pdfioFileGetKeywords`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetKeywords ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetKeywords(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:203](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L203)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a3154217aa0ede6"></a>
## `pdfioFileGetLanguage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetLanguage ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetLanguage(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:204](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L204)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2625f64189c0220"></a>
## `pdfioFileGetModificationDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern time_t pdfioFileGetModificationDate ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `time_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetModificationDate(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:205](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2d1e65c257cc68b"></a>
## `pdfioFileGetName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetName ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetName(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:206](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L206)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_322089d78a78cf0b"></a>
## `pdfioFileGetNumObjs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioFileGetNumObjs ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetNumObjs(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:207](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f84f2a6e707f7fe"></a>
## `pdfioFileGetNumPages`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioFileGetNumPages ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetNumPages(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:208](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L208)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32042c636a7f8331"></a>
## `pdfioFileGetObj`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileGetObj ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetObj(pdf := input_pdf; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:209](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L209)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ab1f53e766b754d"></a>
## `pdfioFileGetPage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioFileGetPage ( pdfio_file_t * pdf , size_t n ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetPage(pdf := input_pdf; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:210](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2cf55b91a7bd2ac7"></a>
## `pdfioFileGetPermissions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `encryption` | `pdfio_encryption_t *` | Parameter of the source C declaration. |

```c
extern pdfio_permission_t pdfioFileGetPermissions ( pdfio_file_t * pdf , pdfio_encryption_t * encryption ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_permission_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetPermissions(pdf := input_pdf; encryption := input_encryption)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:211](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f7dd830c197fdd13"></a>
## `pdfioFileGetProducer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetProducer ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetProducer(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:212](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc819fc664b890e8"></a>
## `pdfioFileGetSubject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetSubject ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetSubject(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:213](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L213)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a1d4e5bcf60b5e4"></a>
## `pdfioFileGetTitle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetTitle ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetTitle(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:214](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L214)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_091a2bb6edade493"></a>
## `pdfioFileGetVersion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioFileGetVersion ( pdfio_file_t * pdf ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileGetVersion(pdf := input_pdf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:215](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c0b0a11ed43c41b"></a>
## `pdfioFileOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `password_cb` | `pdfio_password_cb_t` | Parameter of the source C declaration. |
| `password_data` | `void *` | Parameter of the source C declaration. |
| `error_cb` | `pdfio_error_cb_t` | Parameter of the source C declaration. |
| `error_data` | `void *` | Parameter of the source C declaration. |

```c
extern pdfio_file_t * pdfioFileOpen ( const char * filename , pdfio_password_cb_t password_cb , void * password_data , pdfio_error_cb_t error_cb , void * error_data ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_file_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileOpen(filename := input_filename; password_cb := input_password_cb; password_data := input_password_data; error_cb := input_error_cb; error_data := input_error_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:216](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03fd6e027cc3f3d9"></a>
## `pdfioFileSetAuthor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetAuthor ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetAuthor(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:217](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5e47a2de78ce8d2"></a>
## `pdfioFileSetCreationDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `time_t` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetCreationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetCreationDate(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:218](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9f77c374fa85ccd"></a>
## `pdfioFileSetCreator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetCreator ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetCreator(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:219](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_568f9aab629f302c"></a>
## `pdfioFileSetKeywords`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetKeywords ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetKeywords(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:220](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L220)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3d58a5d9e760e7e"></a>
## `pdfioFileSetLanguage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetLanguage ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetLanguage(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:221](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L221)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e19fdbc3fba785f3"></a>
## `pdfioFileSetModificationDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `time_t` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetModificationDate ( pdfio_file_t * pdf , time_t value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetModificationDate(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:222](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8fa7890f1fc5060"></a>
## `pdfioFileSetPermissions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `permissions` | `pdfio_permission_t` | Parameter of the source C declaration. |
| `encryption` | `pdfio_encryption_t` | Parameter of the source C declaration. |
| `owner_password` | `const char *` | Parameter of the source C declaration. |
| `user_password` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioFileSetPermissions ( pdfio_file_t * pdf , pdfio_permission_t permissions , pdfio_encryption_t encryption , const char * owner_password , const char * user_password ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetPermissions(pdf := input_pdf; permissions := input_permissions; encryption := input_encryption; owner_password := input_owner_password; user_password := input_user_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:223](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a83dc8964710e454"></a>
## `pdfioFileSetSubject`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetSubject ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetSubject(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:224](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e0d9dd90df18127f"></a>
## `pdfioFileSetTitle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |

```c
extern void pdfioFileSetTitle ( pdfio_file_t * pdf , const char * value ) _PDFIO_PUBLIC
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioFileSetTitle(pdf := input_pdf; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:225](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_663a1ea8da87e7af"></a>
## `pdfioImageGetBytesPerLine`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioImageGetBytesPerLine ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

Image object helpers...

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioImageGetBytesPerLine(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:142](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L142) · [pdfio-content.h:143](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L143)


<a id="method-capi_e08c9a4261551b90"></a>
## `pdfioImageGetHeight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern double pdfioImageGetHeight ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioImageGetHeight(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:144](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8bfb63f2398818a"></a>
## `pdfioImageGetWidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern double pdfioImageGetWidth ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `double`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioImageGetWidth(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:145](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34c9ef56968a2b02"></a>
## `pdfioObjClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioObjClose ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjClose(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:227](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7def77c0216898d"></a>
## `pdfioObjCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `srcobj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern pdfio_obj_t * pdfioObjCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcobj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_obj_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjCopy(pdf := input_pdf; srcobj := input_srcobj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:228](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L228)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a06f2cece8653a8"></a>
## `pdfioObjCreateStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |
| `compression` | `pdfio_filter_t` | Parameter of the source C declaration. |

```c
extern pdfio_stream_t * pdfioObjCreateStream ( pdfio_obj_t * obj , pdfio_filter_t compression ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjCreateStream(obj := input_obj; compression := input_compression)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:229](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1d8f3725e17f6ff"></a>
## `pdfioObjGetArray`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern pdfio_array_t * pdfioObjGetArray ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_array_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetArray(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:230](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_58d42c4a492e5772"></a>
## `pdfioObjGetDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern pdfio_dict_t * pdfioObjGetDict ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_dict_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetDict(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:231](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0181f98d2d295c21"></a>
## `pdfioObjGetGeneration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern unsigned short pdfioObjGetGeneration ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `unsigned short`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetGeneration(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:232](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L232)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b90ea813a21b7f01"></a>
## `pdfioObjGetLength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioObjGetLength ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetLength(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:233](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53ab49c41b1c5ba9"></a>
## `pdfioObjGetName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioObjGetName ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetName(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:234](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6656f1208ec031d1"></a>
## `pdfioObjGetNumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioObjGetNumber ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetNumber(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:235](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_347c30898d7522d0"></a>
## `pdfioObjGetSubtype`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioObjGetSubtype ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetSubtype(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:236](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_407e8f1f96cca2c1"></a>
## `pdfioObjGetType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern const char * pdfioObjGetType ( pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjGetType(obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:237](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c66df76a41024d38"></a>
## `pdfioObjOpenStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |
| `decode` | `bool` | Parameter of the source C declaration. |

```c
extern pdfio_stream_t * pdfioObjOpenStream ( pdfio_obj_t * obj , bool decode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioObjOpenStream(obj := input_obj; decode := input_decode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:238](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L238)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3083fee127addc05"></a>
## `pdfioPageCopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `srcpage` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioPageCopy ( pdfio_file_t * pdf , pdfio_obj_t * srcpage ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioPageCopy(pdf := input_pdf; srcpage := input_srcpage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:240](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L240)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0636184d04090281"></a>
## `pdfioPageDictAddColorSpace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `data` | `pdfio_array_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioPageDictAddColorSpace ( pdfio_dict_t * dict , const char * name , pdfio_array_t * data ) _PDFIO_PUBLIC
```

Page dictionary helpers...

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioPageDictAddColorSpace(dict := input_dict; name := input_name; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:147](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L147) · [pdfio-content.h:148](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L148)


<a id="method-capi_594e29f8a624b1d9"></a>
## `pdfioPageDictAddFont`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioPageDictAddFont ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioPageDictAddFont(dict := input_dict; name := input_name; obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:149](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7de139d690938e1"></a>
## `pdfioPageDictAddImage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `pdfio_dict_t *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `obj` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioPageDictAddImage ( pdfio_dict_t * dict , const char * name , pdfio_obj_t * obj ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioPageDictAddImage(dict := input_dict; name := input_name; obj := input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio-content.h:150](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio-content.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e072020267469b5"></a>
## `pdfioPageGetNumStreams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `page` | `pdfio_obj_t *` | Parameter of the source C declaration. |

```c
extern size_t pdfioPageGetNumStreams ( pdfio_obj_t * page ) _PDFIO_PUBLIC
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioPageGetNumStreams(page := input_page)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:241](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efb75499db865525"></a>
## `pdfioPageOpenStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `page` | `pdfio_obj_t *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |
| `decode` | `bool` | Parameter of the source C declaration. |

```c
extern pdfio_stream_t * pdfioPageOpenStream ( pdfio_obj_t * page , size_t n , bool decode ) _PDFIO_PUBLIC
```

**Native result:** `pdfio_stream_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioPageOpenStream(page := input_page; n := input_n; decode := input_decode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:242](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b25329a67df41f71"></a>
## `pdfioStreamClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |

```c
extern bool pdfioStreamClose ( pdfio_stream_t * st ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamClose(st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:244](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73b1d76620870f54"></a>
## `pdfioStreamConsume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioStreamConsume ( pdfio_stream_t * st , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamConsume(st := input_st; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:245](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L245)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2721e1c2d10c5d6"></a>
## `pdfioStreamGetToken`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `bufsize` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioStreamGetToken ( pdfio_stream_t * st , char * buffer , size_t bufsize ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamGetToken(st := input_st; buffer := input_buffer; bufsize := input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:246](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L246)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1b50d6a0e77034a"></a>
## `pdfioStreamPeek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
extern ssize_t pdfioStreamPeek ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamPeek(st := input_st; buffer := input_buffer; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:247](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe9c9099165e144e"></a>
## `pdfioStreamPrintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern bool pdfioStreamPrintf ( pdfio_stream_t * st , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call form:** variadic arguments require a finite typed specialization

Source: [pdfio.h:248](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9577cb75de8d6e2a"></a>
## `pdfioStreamPutChar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `ch` | `int` | Parameter of the source C declaration. |

```c
extern bool pdfioStreamPutChar ( pdfio_stream_t * st , int ch ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamPutChar(st := input_st; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:249](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be635a34b8fe5100"></a>
## `pdfioStreamPuts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |

```c
extern bool pdfioStreamPuts ( pdfio_stream_t * st , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamPuts(st := input_st; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:250](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L250)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37f9b05a7022d43a"></a>
## `pdfioStreamRead`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
extern ssize_t pdfioStreamRead ( pdfio_stream_t * st , void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamRead(st := input_st; buffer := input_buffer; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:251](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b62dbe94266a35d7"></a>
## `pdfioStreamWrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `st` | `pdfio_stream_t *` | Parameter of the source C declaration. |
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
extern bool pdfioStreamWrite ( pdfio_stream_t * st , const void * buffer , size_t bytes ) _PDFIO_PUBLIC
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStreamWrite(st := input_st; buffer := input_buffer; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:252](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f39231666704616"></a>
## `pdfioStringCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |

```c
extern char * pdfioStringCreate ( pdfio_file_t * pdf , const char * s ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Call shape:**

```lm2
document\pdf\pdfio\pdfioStringCreate(pdf := input_pdf; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pdfio.h:254](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L254)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9bc6f4ed40c468d"></a>
## `pdfioStringCreatef`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdf` | `pdfio_file_t *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern char * pdfioStringCreatef ( pdfio_file_t * pdf , const char * format , ... ) _PDFIO_PUBLIC
```

**Native result:** `char *`.

**Call form:** variadic arguments require a finite typed specialization

Source: [pdfio.h:255](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/pdfio.h#L255)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cc0b7c7aa248637"></a>
## `ttfCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `idx` | `size_t` | Parameter of the source C declaration. |
| `err_cb` | `ttf_err_cb_t` | Parameter of the source C declaration. |
| `err_data` | `void *` | Parameter of the source C declaration. |

```c
extern ttf_t * ttfCreate ( const char * filename , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

Functions...

**Native result:** `ttf_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfCreate(filename := input_filename; idx := input_idx; err_cb := input_err_cb; err_data := input_err_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:79](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L79) · [ttf.h:83](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L83)


<a id="method-capi_ca483cd1b5c50341"></a>
## `ttfCreateData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `data_size` | `size_t` | Parameter of the source C declaration. |
| `idx` | `size_t` | Parameter of the source C declaration. |
| `err_cb` | `ttf_err_cb_t` | Parameter of the source C declaration. |
| `err_data` | `void *` | Parameter of the source C declaration. |

```c
extern ttf_t * ttfCreateData ( const void * data , size_t data_size , size_t idx , ttf_err_cb_t err_cb , void * err_data )
```

**Native result:** `ttf_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfCreateData(data := input_data; data_size := input_data_size; idx := input_idx; err_cb := input_err_cb; err_data := input_err_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:84](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebe7fc22008a296f"></a>
## `ttfDelete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern void ttfDelete ( ttf_t * font )
```

**Native result:** `void`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfDelete(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:85](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_507901e4d377d1b0"></a>
## `ttfGetAscent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern int ttfGetAscent ( ttf_t * font )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetAscent(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:86](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a08f36611769fa8"></a>
## `ttfGetBounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |
| `bounds` | `ttf_rect_t *` | Parameter of the source C declaration. |

```c
extern ttf_rect_t * ttfGetBounds ( ttf_t * font , ttf_rect_t * bounds )
```

**Native result:** `ttf_rect_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetBounds(font := input_font; bounds := input_bounds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:87](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76b2cc8cc8b4439f"></a>
## `ttfGetCMap`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |
| `num_cmap` | `size_t *` | Parameter of the source C declaration. |

```c
extern const int * ttfGetCMap ( ttf_t * font , size_t * num_cmap )
```

**Native result:** `const int *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetCMap(font := input_font; num_cmap := input_num_cmap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:88](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_758866442027eea6"></a>
## `ttfGetCapHeight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern int ttfGetCapHeight ( ttf_t * font )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetCapHeight(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:89](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_913a7cbf7661a70c"></a>
## `ttfGetCopyright`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern const char * ttfGetCopyright ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetCopyright(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:90](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea56518d38e0bb4c"></a>
## `ttfGetDescent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern int ttfGetDescent ( ttf_t * font )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetDescent(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:91](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_486997861e5fab56"></a>
## `ttfGetExtents`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |
| `size` | `float` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `extents` | `ttf_rect_t *` | Parameter of the source C declaration. |

```c
extern ttf_rect_t * ttfGetExtents ( ttf_t * font , float size , const char * s , ttf_rect_t * extents )
```

**Native result:** `ttf_rect_t *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetExtents(font := input_font; size := input_size; s := input_s; extents := input_extents)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:92](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_757474180b249c6d"></a>
## `ttfGetFamily`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern const char * ttfGetFamily ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetFamily(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:93](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67c414ed3a794da3"></a>
## `ttfGetItalicAngle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern float ttfGetItalicAngle ( ttf_t * font )
```

**Native result:** `float`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetItalicAngle(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:94](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c1df1181096df88e"></a>
## `ttfGetMaxChar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern int ttfGetMaxChar ( ttf_t * font )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetMaxChar(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:95](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80748c972ef52cd0"></a>
## `ttfGetMinChar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern int ttfGetMinChar ( ttf_t * font )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetMinChar(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:96](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2dc6f4ffcce21db2"></a>
## `ttfGetNumFonts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern size_t ttfGetNumFonts ( ttf_t * font )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetNumFonts(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:97](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0fc0d18ddc682644"></a>
## `ttfGetPostScriptName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern const char * ttfGetPostScriptName ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetPostScriptName(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:98](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e93d65b5c61f2d6"></a>
## `ttfGetStretch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern ttf_stretch_t ttfGetStretch ( ttf_t * font )
```

**Native result:** `ttf_stretch_t`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetStretch(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:99](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59d3d98e69266d4c"></a>
## `ttfGetStyle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern ttf_style_t ttfGetStyle ( ttf_t * font )
```

**Native result:** `ttf_style_t`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetStyle(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:100](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe09e61d9d12d481"></a>
## `ttfGetVersion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern const char * ttfGetVersion ( ttf_t * font )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetVersion(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:101](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_58213007a1871420"></a>
## `ttfGetWeight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern ttf_weight_t ttfGetWeight ( ttf_t * font )
```

**Native result:** `ttf_weight_t`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetWeight(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:103](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50a773a03e338300"></a>
## `ttfGetWidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |
| `ch` | `int` | Parameter of the source C declaration. |

```c
extern int ttfGetWidth ( ttf_t * font , int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetWidth(font := input_font; ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:102](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46f241ec40a24c41"></a>
## `ttfGetXHeight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern int ttfGetXHeight ( ttf_t * font )
```

**Native result:** `int`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfGetXHeight(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:104](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_977f09f213b685a7"></a>
## `ttfIsFixedPitch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `font` | `ttf_t *` | Parameter of the source C declaration. |

```c
extern bool ttfIsFixedPitch ( ttf_t * font )
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\pdf\pdfio\ttfIsFixedPitch(font := input_font)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ttf.h:105](https://github.com/michaelrsweet/pdfio/blob/fb05e16bb2ae8cf1b1101669b236401dcb36c906/ttf.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
