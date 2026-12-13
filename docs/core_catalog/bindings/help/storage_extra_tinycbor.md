# storage_extra:tinycbor — method reference

Pinned source version: `CMake project 7.2, library VERSION 0.7.2; pinned snapshot`. License: MIT.

<a id="example"></a>
## LMX example · `cbor_encoder_get_buffer_size`

Use `cbor_encode_uint` to write 24 into an eight-byte buffer. Measure the result using the original buffer pointer.

```lm2
EncodedBytes:
    const: @document\binary\tinycbor\CborEncoder: encoder
    const: @uint8_t: buffer
    return: size_t
    run:
        return: document\binary\tinycbor\cbor_encoder_get_buffer_size(encoder buffer)
```

The length is 2. The first CBOR byte signals the encoding and the second holds 24.

[`cbor_encoder_get_buffer_size`](#method-capi_b4614a8ac8da2f6c)

## Practical examples

- [Visit TinyCBOR array items](#scenario-more_data_tinycbor_array)

## Function examples

[`cbor_encoder_get_extra_bytes_needed`](#worked-capi_a902960495df5f9d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_fd9b235559a8a400"></a>
## `cbor_encode_boolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `native_bool` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_boolean ( CborEncoder * encoder , bool value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_boolean`](../document.lm2#L15633):**

```lm2
document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
```

**Implementation in header:** [cbor.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255) · [LMX adapter: document.lm2:15626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15626)

Source: [cbor.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255) · [LMX adapter: document.lm2:15626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:255 (tinycbor: cbor_encode_boolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255) · [LMX adapter: document.lm2:15626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15626)


<a id="method-capi_9897ab74852ae1c3"></a>
## `cbor_encode_byte_string`

Appends the byte string `string` of length `length` to the CBOR stream provided by `encoder.` CBOR byte strings are arbitrary raw data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `string` | `const: @uint8_t` | Source bytes to encode as a CBOR byte string. † |
| `length` | `size_t` | Length in bytes of the supplied string or encoded data. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_byte_string ( CborEncoder * encoder , const uint8_t * string , size_t length )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_byte_string`](../document.lm2#L15565):**

```lm2
document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
```

<details>
<summary>Details from the library documentation</summary>

sa: cbor_encode_text_stringz, cbor_encode_text_string

</details>

**C implementation:** [cborencoder.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-463)

Source: [cborencoder.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-457) · [cbor.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-251) · [LMX adapter: document.lm2:15554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15554) · [cborencoder.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:251 (tinycbor: cbor_encode_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-251) · [LMX adapter: document.lm2:15554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15554)


<a id="method-capi_2ec45fef08afa3c8"></a>
## `cbor_encode_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `double` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_double ( CborEncoder * encoder , double value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_double`](../document.lm2#L15590):**

```lm2
document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
```

**Implementation in header:** [cbor.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267) · [LMX adapter: document.lm2:15583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15583)

Source: [cbor.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267) · [LMX adapter: document.lm2:15583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:267 (tinycbor: cbor_encode_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267) · [LMX adapter: document.lm2:15583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15583)


<a id="method-capi_667e2f5d3be5a8fa"></a>
## `cbor_encode_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `float` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_float ( CborEncoder * encoder , float value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_float`](../document.lm2#L15602):**

```lm2
document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
```

**Implementation in header:** [cbor.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265) · [LMX adapter: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

Source: [cbor.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265) · [LMX adapter: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:265 (tinycbor: cbor_encode_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265) · [LMX adapter: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)


<a id="method-capi_5ad9e83294d022bc"></a>
## `cbor_encode_float_as_half_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `float` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_float_as_half_float ( CborEncoder * encoder , float value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_float_as_half_float`](../document.lm2#L15608):**

```lm2
document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
```

**C implementation:** [cborencoder_float.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=en#line-32)

Source: [cbor.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-264) · [LMX adapter: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:264 (tinycbor: cbor_encode_float_as_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-264) · [LMX adapter: document.lm2:15595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15595)


<a id="method-capi_7a72603aae96a3cf"></a>
## `cbor_encode_floating_point`

Appends the floating-point value of type `fpType` and pointed to by \a value to the CBOR stream provided by `encoder.` The value of `fpType` must be one of CborHalfFloatType, CborFloatType or CborDoubleType, otherwise the behavior of this function is undefined.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `fpType` | `CborType` | CBOR floating-point width/type used to interpret and encode the supplied numeric bytes. † |
| `value` | `const: @` | Address of the floating-point representation to encode, with the width selected by this operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_floating_point ( CborEncoder * encoder , CborType fpType , const void * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_floating_point`](../document.lm2#L15504):**

```lm2
document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
```

<details>
<summary>Details from the library documentation</summary>

This function is useful for code that needs to pass through floating point
values but does not wish to have the actual floating-point code.

sa: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

</details>

**C implementation:** [cborencoder.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-409)

Source: [cborencoder.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-398) · [cbor.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-252) · [LMX adapter: document.lm2:15491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15491) · [cborencoder.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:252 (tinycbor: cbor_encode_floating_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-252) · [LMX adapter: document.lm2:15491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15491)


<a id="method-capi_516d0e40f68be172"></a>
## `cbor_encode_half_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `const: @` | Address of the floating-point representation to encode, with the width selected by this operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_half_float ( CborEncoder * encoder , const void * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_half_float`](../document.lm2#L15578):**

```lm2
document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
```

**Implementation in header:** [cbor.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262) · [LMX adapter: document.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15570)

Source: [cbor.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262) · [LMX adapter: document.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15570)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:262 (tinycbor: cbor_encode_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262) · [LMX adapter: document.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15570)


<a id="method-capi_870a3e6cf75adef5"></a>
## `cbor_encode_int`

Appends the signed 64-bit integer `value` to the CBOR stream provided by encoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `int64_t` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_int ( CborEncoder * encoder , int64_t value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_int`](../document.lm2#L15621):**

```lm2
document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
```

<details>
<summary>Details from the library documentation</summary>

sa: cbor_encode_negative_int, cbor_encode_uint

</details>

**C implementation:** [cborencoder.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-372)

Source: [cborencoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-366) · [cbor.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-244) · [LMX adapter: document.lm2:15613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15613) · [cborencoder.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:244 (tinycbor: cbor_encode_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-244) · [LMX adapter: document.lm2:15613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15613)


<a id="method-capi_804ef0db8e4520bf"></a>
## `cbor_encode_negative_int`

Appends the negative 64-bit integer whose absolute value is \a absolute_value to the CBOR stream provided by `encoder.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `absolute_value` | `uint64_t` | Magnitude of the negative integer to encode; zero denotes the special magnitude 2^64. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_negative_int ( CborEncoder * encoder , uint64_t absolute_value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_negative_int`](../document.lm2#L15721):**

```lm2
document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
```

<details>
<summary>Details from the library documentation</summary>

If the value `absolute_value` is zero, this function encodes -2^64.

sa: cbor_encode_uint, cbor_encode_int

</details>

**C implementation:** [cborencoder.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-361)

Source: [cborencoder.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-353) · [cbor.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-245) · [LMX adapter: document.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15711) · [cborencoder.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-353)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:245 (tinycbor: cbor_encode_negative_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-245) · [LMX adapter: document.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15711)


<a id="method-capi_0c319438c6713f6e"></a>
## `cbor_encode_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_null ( CborEncoder * encoder )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_null`](../document.lm2#L16191):**

```lm2
document\binary\tinycbor\cbor_encode_null(input_encoder)
```

**Implementation in header:** [cbor.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257) · [LMX adapter: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

Source: [cbor.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257) · [LMX adapter: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:257 (tinycbor: cbor_encode_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257) · [LMX adapter: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)


<a id="method-capi_19d3364e050caf23"></a>
## `cbor_encode_raw`

Puts the data of length `length` in `raw` into to the encoding buffer of \a encoder. This function can be used if you have stored CBOR encoded data and want to push it to your current encoding buffer. Be aware, you are responsible for the data in `raw` is valid and that the validity of the resulting stream after this operation remains valid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `raw` | `const: @uint8_t` | Already encoded CBOR bytes to append to the output stream. † |
| `length` | `size_t` | Length in bytes of the supplied string or encoded data. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_raw ( CborEncoder * encoder , const uint8_t * raw , size_t length )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_raw`](../document.lm2#L15550):**

```lm2
document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
```

<details>
<summary>Details from the library documentation</summary>

sa: CborError cbor_encode_byte_string

</details>

**C implementation:** [cborencoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-489)

Source: [cborencoder.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-480) · [cbor.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-253) · [LMX adapter: document.lm2:15537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15537) · [cborencoder.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:253 (tinycbor: cbor_encode_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-253) · [LMX adapter: document.lm2:15537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15537)


<a id="method-capi_f09bcc52bab29783"></a>
## `cbor_encode_simple_value`

Appends the CBOR Simple Type of value `value` to the CBOR stream provided by encoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `uint8_t` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_simple_value ( CborEncoder * encoder , uint8_t value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_simple_value`](../document.lm2#L15746):**

```lm2
document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
```

<details>
<summary>Details from the library documentation</summary>

This function may return error CborErrorIllegalSimpleType if the `value`
variable contains a number that is not a valid simple type.

</details>

**C implementation:** [cborencoder.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-388)

Source: [cborencoder.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-381) · [cbor.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-246) · [LMX adapter: document.lm2:15738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15738) · [cborencoder.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:246 (tinycbor: cbor_encode_simple_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-246) · [LMX adapter: document.lm2:15738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15738)


<a id="method-capi_3c731a0a6687cfab"></a>
## `cbor_encode_tag`

Appends the CBOR tag `tag` to the CBOR stream provided by `encoder.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `tag` | `CborTag` | CBOR semantic tag number to emit before the tagged item. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_tag ( CborEncoder * encoder , CborTag tag )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_tag`](../document.lm2#L15486):**

```lm2
document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
```

<details>
<summary>Details from the library documentation</summary>

sa: CborTag

</details>

**C implementation:** [cborencoder.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-432)

Source: [cborencoder.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-427) · [cbor.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-247) · [LMX adapter: document.lm2:15478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15478) · [cborencoder.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-427)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:247 (tinycbor: cbor_encode_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-247) · [LMX adapter: document.lm2:15478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15478)


<a id="method-capi_0a4e4e1df444fd28"></a>
## `cbor_encode_text_string`

Appends the text string `string` of length `length` to the CBOR stream provided by `encoder.` CBOR requires that `string` be valid UTF-8, but TinyCBOR makes no verification of correctness.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `string` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Length in bytes of the supplied string or encoded data. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_text_string ( CborEncoder * encoder , const char * string , size_t length )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_text_string`](../document.lm2#L15532):**

```lm2
document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
```

<details>
<summary>Details from the library documentation</summary>

sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

</details>

**C implementation:** [cborencoder.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-475)

Source: [cborencoder.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-468) · [cbor.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-248) · [LMX adapter: document.lm2:15521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15521) · [cborencoder.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-468)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:248 (tinycbor: cbor_encode_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-248) · [LMX adapter: document.lm2:15521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15521)


<a id="method-capi_2c514d2518f2afbb"></a>
## `cbor_encode_text_stringz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `string` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_text_stringz ( CborEncoder * encoder , const char * string )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_text_stringz`](../document.lm2#L15516):**

```lm2
document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
```

**Implementation in header:** [cbor.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249) · [LMX adapter: document.lm2:15509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15509)

Source: [cbor.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249) · [LMX adapter: document.lm2:15509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15509)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:249 (tinycbor: cbor_encode_text_stringz)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249) · [LMX adapter: document.lm2:15509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15509)


<a id="method-capi_0b001572144f2387"></a>
## `cbor_encode_uint`

Appends the unsigned 64-bit integer `value` to the CBOR stream provided by encoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `uint64_t` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_uint ( CborEncoder * encoder , uint64_t value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_uint`](../document.lm2#L15733):**

```lm2
document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
```

<details>
<summary>Details from the library documentation</summary>

sa: cbor_encode_negative_int, cbor_encode_int

</details>

**C implementation:** [cborencoder.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-348)

Source: [cborencoder.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-342) · [cbor.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-243) · [LMX adapter: document.lm2:15725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15725) · [cborencoder.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-342)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:243 (tinycbor: cbor_encode_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-243) · [LMX adapter: document.lm2:15725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15725)


<a id="method-capi_e7f2f7406fd20a8b"></a>
## `cbor_encode_undefined`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_undefined ( CborEncoder * encoder )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_undefined`](../document.lm2#L16196):**

```lm2
document\binary\tinycbor\cbor_encode_undefined(input_encoder)
```

**Implementation in header:** [cbor.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259) · [LMX adapter: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

Source: [cbor.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259) · [LMX adapter: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:259 (tinycbor: cbor_encode_undefined)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259) · [LMX adapter: document.lm2:16186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16186)


<a id="method-capi_ff38cfdaaceea25a"></a>
## `cbor_encoder_close_container`

Closes the CBOR container (array or map) provided by `containerEncoder` and updates the CBOR stream provided by `encoder.` Both parameters must be the same as were passed to cbor_encoder_create_array() or cbor_encoder_create_map().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `containerEncoder` | `const: @CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

**Native result:** `CborError`.

**Call shape [`cbor_encoder_close_container`](../document.lm2#L15683):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
```

<details>
<summary>Details from the library documentation</summary>

Since version 0.5, this function verifies that the number of items (or pairs
of items, in the case of a map) was correct. It is no longer necessary to call
cbor_encoder_close_container_checked() instead.

sa: cbor_encoder_create_array(), cbor_encoder_create_map()

</details>

**C implementation:** [cborencoder.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-580)

Source: [cborencoder.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-568) · [cbor.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-272) · [LMX adapter: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:272 (tinycbor: cbor_encoder_close_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-272) · [LMX adapter: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)


<a id="method-capi_3be371876f420812"></a>
## `cbor_encoder_close_container_checked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `containerEncoder` | `const: @CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container_checked ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

**Native result:** `CborError`.

**Call shape [`cbor_encoder_close_container_checked`](../document.lm2#L15689):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
```

<details>
<summary>Details from the library documentation</summary>

deprecated:

Closes the CBOR container (array or map) provided by `containerEncoder` and
updates the CBOR stream provided by `encoder.` Both parameters must be the
same as were passed to cbor_encoder_create_array() or
cbor_encoder_create_map().

Prior to version 0.5, cbor_encoder_close_container() did not check the
number of items added. Since that version, it does and now
cbor_encoder_close_container_checked() is no longer needed.

sa: cbor_encoder_create_array(), cbor_encoder_create_map()

</details>

**C implementation:** [cborencoder_close_container_checked.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=en#line-48)

Source: [cborencoder_close_container_checked.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=en#line-34) · [cbor.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-273) · [LMX adapter: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:273 (tinycbor: cbor_encoder_close_container_checked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-273) · [LMX adapter: document.lm2:15673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15673)


<a id="method-capi_b6416bcee224a875"></a>
## `cbor_encoder_create_array`

Creates a CBOR array in the CBOR stream provided by `parentEncoder` and initializes `arrayEncoder` so that items can be added to the array using the CborEncoder functions. The array must be terminated by calling either cbor_encoder_close_container() or cbor_encoder_close_container_checked() with the same `encoder` and `arrayEncoder` parameters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `arrayEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `length` | `size_t` | Number of array items to encode, or the API indefinite-length marker. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encoder_create_array ( CborEncoder * parentEncoder , CborEncoder * arrayEncoder , size_t length )
```

**Native result:** `CborError`.

**Call shape [`cbor_encoder_create_array`](../document.lm2#L15651):**

```lm2
document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
```

<details>
<summary>Details from the library documentation</summary>

The number of items inserted into the array must be exactly `length` items,
otherwise the stream is invalid. If the number of items is not known when
creating the array, the constant `CborIndefiniteLength` may be passed as
length instead, and an indefinite length array is created.

sa: cbor_encoder_create_map

</details>

**C implementation:** [cborencoder.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-537)

Source: [cborencoder.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-523) · [cbor.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-270) · [LMX adapter: document.lm2:15638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15638) · [cborencoder.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:270 (tinycbor: cbor_encoder_create_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-270) · [LMX adapter: document.lm2:15638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15638)

<a id="scenario-more_data_tinycbor_array"></a>
**Visit TinyCBOR array items**

Encode two integers into an array with a declared length. Checked container closure detects a mismatch between the declared and actual element count.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_tinycbor.lm2"

TinycborArray:
    return: int
    run:
        [32]uint8_t: bytes
        document\binary\tinycbor\CborEncoder: encoder
        document\binary\tinycbor\CborEncoder: array
        document\binary\tinycbor\CborParser: parser
        document\binary\tinycbor\CborValue: root
        document\binary\tinycbor\CborValue: item
        int: first
        int: second
        document\binary\cbor_encoder_init(@encoder, @bytes[0], 32, 0)
        Standard\assert(document\binary\cbor_encoder_create_array(@encoder, @array, 2) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_encode_int(@array, 7) = TinyCborNative\CborNoError() && document\binary\cbor_encode_int(@array, -2) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_encoder_close_container_checked(@encoder, @array) = TinyCborNative\CborNoError())
        size_t: length := document\binary\cbor_encoder_get_buffer_size(@encoder, @bytes[0])
        Standard\assert(length = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
        Standard\assert(document\binary\cbor_parser_init(@bytes[0], length, 0, @parser, @root) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_value_enter_container(@root, @item) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_value_get_int(@item, @first) = TinyCborNative\CborNoError() && first = 7)
        Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError())
        Standard\assert(document\binary\cbor_value_get_int(@item, @second) = TinyCborNative\CborNoError() && second = -2)
        Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@item))
        Standard\assert(document\binary\cbor_value_leave_container(@root, @item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@root))
        Standard\puts("TinyCBOR array: 7, -2; 3 bytes")
        return: 0
```

Read 7 and -2 by advancing the iterator, then verify the array and complete input are exhausted. Output uses the same canonical bytes 82 07 21.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.lm3&lang=en&ref=main#line-1)


<a id="method-capi_51dca7d4afcb8b06"></a>
## `cbor_encoder_create_map`

Creates a CBOR map in the CBOR stream provided by `parentEncoder` and initializes `mapEncoder` so that items can be added to the map using the CborEncoder functions. The map must be terminated by calling either cbor_encoder_close_container() or cbor_encoder_close_container_checked() with the same `encoder` and `mapEncoder` parameters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `mapEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `length` | `size_t` | Number of key/value pairs to encode, or the API indefinite-length marker. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encoder_create_map ( CborEncoder * parentEncoder , CborEncoder * mapEncoder , size_t length )
```

**Native result:** `CborError`.

**Call shape [`cbor_encoder_create_map`](../document.lm2#L15668):**

```lm2
document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
```

<details>
<summary>Details from the library documentation</summary>

The number of pair of items inserted into the map must be exactly `length`
items, otherwise the stream is invalid. If the number is not known
when creating the map, the constant `CborIndefiniteLength` may be passed as
length instead, and an indefinite length map is created.

Implementation limitation:  TinyCBOR cannot encode more than SIZE_MAX/2
key-value pairs in the stream. If the length `length` is larger than this
value (and is not `CborIndefiniteLength`), this function returns error
CborErrorDataTooLarge.

sa: cbor_encoder_create_array

</details>

**C implementation:** [cborencoder.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-561)

Source: [cborencoder.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-542) · [cbor.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-271) · [LMX adapter: document.lm2:15655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15655) · [cborencoder.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-542)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:271 (tinycbor: cbor_encoder_create_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-271) · [LMX adapter: document.lm2:15655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15655)


<a id="method-capi_b4614a8ac8da2f6c"></a>
## `cbor_encoder_get_buffer_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `const: @CborEncoder` | CBOR encoder state for writing values and containers. † |
| `buffer` | `const: @uint8_t` | Start of the destination CBOR encoding buffer. † |

**LMX result type:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_buffer_size ( const CborEncoder * encoder , const uint8_t * buffer )
```

**Native result:** `size_t`.

**Call shape [`cbor_encoder_get_buffer_size`](../document.lm2#L15815):**

```lm2
document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
```

**Implementation in header:** [cbor.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280) · [LMX adapter: document.lm2:15808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15808)

Source: [cbor.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280) · [LMX adapter: document.lm2:15808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15808)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:280 (tinycbor: cbor_encoder_get_buffer_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280) · [LMX adapter: document.lm2:15808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15808)


<a id="method-capi_a902960495df5f9d"></a>
## `cbor_encoder_get_extra_bytes_needed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `const: @CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_extra_bytes_needed ( const CborEncoder * encoder )
```

**Native result:** `size_t`.

**Call shape [`cbor_encoder_get_extra_bytes_needed`](../document.lm2#L16254):**

```lm2
document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
```

<a id="worked-capi_a902960495df5f9d"></a>
**LMX example · `cbor_encoder_get_extra_bytes_needed`**

Compare the result of `cbor_encoder_get_extra_bytes_needed` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(encoder)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [cbor.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285) · [LMX adapter: document.lm2:16249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16249)

Source: [cbor.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285) · [LMX adapter: document.lm2:16249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:285 (tinycbor: cbor_encoder_get_extra_bytes_needed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285) · [LMX adapter: document.lm2:16249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16249)


<a id="method-capi_1cbc8a834cc08c9e"></a>
## `cbor_encoder_init`

Initializes a CborEncoder structure `encoder` by pointing it to buffer \a buffer of size `size.` The `flags` field is currently unused and must be zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `buffer` | `@uint8_t` | Start of the destination CBOR encoding buffer. † |
| `size` | `size_t` | Capacity of the destination encoding buffer in bytes. † |
| `flags` | `int` | Reserved encoder-initialization flags; the documented value is zero. † |

```c
CBOR_API void cbor_encoder_init ( CborEncoder * encoder , uint8_t * buffer , size_t size , int flags )
```

**Native result:** `void`.

**Call shape [`cbor_encoder_init`](../document.lm2#L15706):**

```lm2
document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
```

**C implementation:** [cborencoder.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-195)

Source: [cborencoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-190) · [cbor.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-241) · [LMX adapter: document.lm2:15694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15694) · [cborencoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:241 (tinycbor: cbor_encoder_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-241) · [LMX adapter: document.lm2:15694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15694)


<a id="method-capi_0c0b86380a757226"></a>
## `cbor_encoder_init_writer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `writer` | `CborEncoderWriteFunction` | Callback that receives encoded CBOR bytes for a custom output destination. † |
| `arg3` | `@` | Application context passed to the custom CBOR reader, writer or presentation callback selected by this operation. † |

```c
CBOR_API void cbor_encoder_init_writer ( CborEncoder * encoder , CborEncoderWriteFunction writer , void * )
```

**Native result:** `void`.

**Call shape [`cbor_encoder_init_writer`](../document.lm2#L15473):**

```lm2
document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
```

**C implementation:** [cborencoder.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-203)

Source: [cbor.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-242) · [LMX adapter: document.lm2:15464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15464) · [cborencoder.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-203)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:242 (tinycbor: cbor_encoder_init_writer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-242) · [LMX adapter: document.lm2:15464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15464)


<a id="method-capi_af53907239dc3b15"></a>
## `cbor_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `CborError` | CBOR error code whose explanatory text is requested. † |

**LMX result type:** `const: @char`.

```c
CBOR_API const char * cbor_error_string ( CborError error )
```

**Native result:** `const char *`.

**Call shape [`cbor_error_string`](../document.lm2#L15369):**

```lm2
document\binary\tinycbor\cbor_error_string(input_error)
```

**C implementation:** [cborerrorstrings.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborerrorstrings.c&lang=en#line-80)

Source: [cbor.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-206) · [LMX adapter: document.lm2:15364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15364)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:206 (tinycbor: cbor_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-206) · [LMX adapter: document.lm2:15364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15364)


<a id="method-capi_7bc3525d35c88fd2"></a>
## `cbor_parser_init`

Initializes the CBOR parser for parsing `size` bytes beginning at \a buffer. Parsing will use flags set in `flags.` The iterator to the first element is returned in `it.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @uint8_t` | Encoded CBOR byte stream to parse. † |
| `size` | `size_t` | Number of available encoded CBOR bytes. † |
| `flags` | `uint32_t` | CBOR parser global flags controlling decoding. † |
| `parser` | `@CborParser` | Parser state for the encoded CBOR document. † |
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_parser_init ( const uint8_t * buffer , size_t size , uint32_t flags , CborParser * parser , CborValue * it )
```

**Native result:** `CborError`.

**Call shape [`cbor_parser_init`](../document.lm2#L15459):**

```lm2
document\binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
```

<details>
<summary>Details from the library documentation</summary>

The `parser` structure needs to remain valid throughout the decoding
process. It is not thread-safe to share one CborParser among multiple
threads iterating at the same time, but the object can be copied so multiple
threads can iterate.

</details>

**C implementation:** [cborparser.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-336)

Source: [cborparser.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-326) · [cbor.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-355) · [LMX adapter: document.lm2:15444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15444) · [cborparser.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-326)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:355 (tinycbor: cbor_parser_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-355) · [LMX adapter: document.lm2:15444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15444)


<a id="method-capi_f644a2459f438ebc"></a>
## `cbor_parser_init_reader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ops` | `const: @struct_CborParserOperations` | Custom input-operation table used by the CBOR parser to obtain encoded bytes. † |
| `parser` | `@CborParser` | Parser state for the encoded CBOR document. † |
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `token` | `@` | Application context passed to the custom CBOR reader, writer or presentation callback selected by this operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_parser_init_reader ( const struct CborParserOperations * ops , CborParser * parser , CborValue * it , void * token )
```

**Native result:** `CborError`.

**Call shape [`cbor_parser_init_reader`](../document.lm2#L16181):**

```lm2
document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
```

**C implementation:** [cborparser.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-348)

Source: [cbor.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-356) · [LMX adapter: document.lm2:16168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:356 (tinycbor: cbor_parser_init_reader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-356) · [LMX adapter: document.lm2:16168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16168)


<a id="method-capi_2937b388cc5104b3"></a>
## `cbor_value_advance`

Advances the CBOR value `it` by one element, skipping over containers. Unlike cbor_value_advance_fixed(), this function can be called on a CBOR value of any type. However, if the type is a container (map or array) or a string with a chunked payload, this function will not run in constant time and will recurse into itself (it will run on O(n) time for the number of elements or chunks and will use O(n) memory for the number of nested containers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_advance ( CborValue * it )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_advance`](../document.lm2#L16210):**

```lm2
document\binary\tinycbor\cbor_value_advance(input_it)
```

<details>
<summary>Details from the library documentation</summary>

The number of recursions can be limited at compile time to avoid stack
exhaustion in constrained systems.

sa: cbor_value_at_end(), cbor_value_advance_fixed(), cbor_value_enter_container(), cbor_value_leave_container()

</details>

**C implementation:** [cborparser.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-506)

Source: [cborparser.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-492) · [cbor.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-366) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:366 (tinycbor: cbor_value_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-366) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)


<a id="method-capi_784ecb09187f3ec5"></a>
## `cbor_value_advance_fixed`

Advances the CBOR value `it` by one fixed-size position. Fixed-size types are: integers, tags, simple types (including boolean, null and undefined values) and floating point types.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_advance_fixed ( CborValue * it )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_advance_fixed`](../document.lm2#L16217):**

```lm2
document\binary\tinycbor\cbor_value_advance_fixed(input_it)
```

<details>
<summary>Details from the library documentation</summary>

If the type is not of fixed size, this function has undefined behavior. Code
must be sure that the current type is one of the fixed-size types before
calling this function. This function is provided because it can guarantee
that it runs in constant time (O(1)).

If the caller is not able to determine whether the type is fixed or not, code
can use the cbor_value_advance() function instead.

sa: cbor_value_at_end(), cbor_value_advance(), cbor_value_enter_container(), cbor_value_leave_container()

</details>

**C implementation:** [cborparser.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-454)

Source: [cborparser.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-439) · [cbor.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-365) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:365 (tinycbor: cbor_value_advance_fixed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-365) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)


<a id="method-capi_1af0653482f65322"></a>
## `cbor_value_at_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_at_end ( const CborValue * it )
```

**Native result:** `bool`.

**Call shape [`cbor_value_at_end`](../document.lm2#L16285):**

```lm2
document\binary\tinycbor\cbor_value_at_end(input_it)
```

**Implementation in header:** [cbor.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360) · [LMX adapter: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16280)

Source: [cbor.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360) · [LMX adapter: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:360 (tinycbor: cbor_value_at_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360) · [LMX adapter: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16280)


<a id="method-capi_aad7518bc060bdde"></a>
## `cbor_value_begin_string_iteration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_begin_string_iteration ( CborValue * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_begin_string_iteration`](../document.lm2#L16239):**

```lm2
document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
```

**Implementation in header:** [cbor.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533) · [LMX adapter: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

Source: [cbor.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533) · [LMX adapter: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:533 (tinycbor: cbor_value_begin_string_iteration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533) · [LMX adapter: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)


<a id="method-capi_096c8c82958c03c6"></a>
## `cbor_value_calculate_string_length`

Calculates the length of the byte or text string that `value` points to and stores it in `len.` If the iterator `value` does not point to a text string or a byte string, the behaviour is undefined, so checking with \ref cbor_value_get_type, with `cbor_value_is_text_string` or \ref cbor_value_is_byte_string is recommended.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the decoded string or current string-chunk length in bytes. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_calculate_string_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_calculate_string_length`](../document.lm2#L16083):**

```lm2
document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
```

<details>
<summary>Details from the library documentation</summary>

This function is different from cbor_value_get_string_length() in that it
calculates the length even for strings sent in chunks. For that reason, this
function may not run in constant time (it will run in O(n) time on the
number of chunks). It does use constant memory (O(1)).

note: On 32-bit platforms, this function will return error condition of \ref
CborErrorDataTooLarge if the stream indicates a length that is too big to
fit in 32-bit.

sa: cbor_value_get_string_length(), cbor_value_copy_text_string(), cbor_value_copy_byte_string(), cbor_value_is_length_known()

</details>

**C implementation:** [cborparser.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-954)

Source: [cborparser.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-936) · [cbor.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-491) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073) · [cborparser.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-936)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:491 (tinycbor: cbor_value_calculate_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-491) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)


<a id="method-capi_05cab97bd7031e86"></a>
## `cbor_value_copy_byte_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@uint8_t` | Destination buffer receiving the decoded string contents. † |
| `buflen` | `@size_t` | On entry, destination capacity in bytes; receives the string length required or copied by the operation. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_byte_string ( const CborValue * value , uint8_t * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_copy_byte_string`](../document.lm2#L16148):**

```lm2
document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
```

**Implementation in header:** [cbor.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499) · [LMX adapter: document.lm2:16136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16136)

Source: [cbor.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499) · [LMX adapter: document.lm2:16136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16136)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:499 (tinycbor: cbor_value_copy_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499) · [LMX adapter: document.lm2:16136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16136)


<a id="method-capi_d0c93f6cd720fd8a"></a>
## `cbor_value_copy_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@char` | Destination buffer receiving the decoded string contents. † |
| `buflen` | `@size_t` | On entry, destination capacity in bytes; receives the string length required or copied by the operation. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_text_string ( const CborValue * value , char * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_copy_text_string`](../document.lm2#L15937):**

```lm2
document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
```

**Implementation in header:** [cbor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493) · [LMX adapter: document.lm2:15925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15925)

Source: [cbor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493) · [LMX adapter: document.lm2:15925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15925)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:493 (tinycbor: cbor_value_copy_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493) · [LMX adapter: document.lm2:15925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15925)


<a id="method-capi_e9508f1d1f19ca9e"></a>
## `cbor_value_dup_byte_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@@uint8_t` | Receives the newly allocated copy of the decoded string. † |
| `buflen` | `@size_t` | Receives the length of the duplicated string in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_byte_string ( const CborValue * value , uint8_t * * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_dup_byte_string`](../document.lm2#L16057):**

```lm2
document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
```

**Implementation in header:** [cbor.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512) · [LMX adapter: document.lm2:16046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16046)

Source: [cbor.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512) · [LMX adapter: document.lm2:16046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16046)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:512 (tinycbor: cbor_value_dup_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512) · [LMX adapter: document.lm2:16046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16046)


<a id="method-capi_02b53f8dda3c1959"></a>
## `cbor_value_dup_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@@char` | Receives the newly allocated copy of the decoded string. † |
| `buflen` | `@size_t` | Receives the length of the duplicated string in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_text_string ( const CborValue * value , char * * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_dup_text_string`](../document.lm2#L16041):**

```lm2
document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
```

**Implementation in header:** [cbor.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506) · [LMX adapter: document.lm2:16030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16030)

Source: [cbor.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506) · [LMX adapter: document.lm2:16030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16030)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:506 (tinycbor: cbor_value_dup_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506) · [LMX adapter: document.lm2:16030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16030)


<a id="method-capi_2c632f573490ee80"></a>
## `cbor_value_enter_container`

Creates a CborValue iterator pointing to the first element of the container represented by `it` and saves it in `recursed.` The `it` container object needs to be kept and passed again to cbor_value_leave_container() in order to continue iterating past this container.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `recursed` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_enter_container ( const CborValue * it , CborValue * recursed )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_enter_container`](../document.lm2#L15920):**

```lm2
document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
```

<details>
<summary>Details from the library documentation</summary>

The `it` CborValue iterator must point to a container.

sa: cbor_value_is_container(), cbor_value_leave_container(), cbor_value_advance()

</details>

**C implementation:** [cborparser.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-569)

Source: [cborparser.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-559) · [cbor.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-369) · [LMX adapter: document.lm2:15910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15910)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:369 (tinycbor: cbor_value_enter_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-369) · [LMX adapter: document.lm2:15910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15910)


<a id="method-capi_fe4672b56ff872cf"></a>
## `cbor_value_finish_string_iteration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_finish_string_iteration ( CborValue * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_finish_string_iteration`](../document.lm2#L16244):**

```lm2
document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
```

**Implementation in header:** [cbor.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541) · [LMX adapter: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

Source: [cbor.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541) · [LMX adapter: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:541 (tinycbor: cbor_value_finish_string_iteration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541) · [LMX adapter: document.lm2:16234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16234)


<a id="method-capi_f3637be11f866796"></a>
## `cbor_value_get_array_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the number of items in the CBOR array. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_array_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_array_length`](../document.lm2#L16089):**

```lm2
document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
```

**Implementation in header:** [cbor.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)

Source: [cbor.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:570 (tinycbor: cbor_value_get_array_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)


<a id="method-capi_a607f29694608a30"></a>
## `cbor_value_get_boolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@native_bool` | Receives the decoded Boolean value. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_boolean ( const CborValue * value , bool * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_boolean`](../document.lm2#L16025):**

```lm2
document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
```

**Implementation in header:** [cbor.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:16018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16018)

Source: [cbor.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:16018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16018)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:393 (tinycbor: cbor_value_get_boolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393) · [LMX adapter: document.lm2:16018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16018)


<a id="method-capi_745d8feb8134ec17"></a>
## `cbor_value_get_byte_string_chunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `bufferptr` | `const: @@uint8_t` | Receives the address of the current decoded string chunk within the encoded input. † |
| `len` | `@size_t` | Receives the size of the current string chunk in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_byte_string_chunk ( const CborValue * value , const uint8_t * * bufferptr , size_t * len , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_byte_string_chunk`](../document.lm2#L15881):**

```lm2
document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
```

**Implementation in header:** [cbor.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15869)

Source: [cbor.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15869)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:555 (tinycbor: cbor_value_get_byte_string_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555) · [LMX adapter: document.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15869)


<a id="method-capi_f4720e281781dbf1"></a>
## `cbor_value_get_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_double ( const CborValue * value , double * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_double`](../document.lm2#L15949):**

```lm2
document\binary\tinycbor\cbor_value_get_double(input_value input_result)
```

**Implementation in header:** [cbor.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15942)

Source: [cbor.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15942)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:626 (tinycbor: cbor_value_get_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626) · [LMX adapter: document.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15942)


<a id="method-capi_b567ed393663c1b9"></a>
## `cbor_value_get_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@float` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_float ( const CborValue * value , float * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_float`](../document.lm2#L15961):**

```lm2
document\binary\tinycbor\cbor_value_get_float(input_value input_result)
```

**Implementation in header:** [cbor.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)

Source: [cbor.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:614 (tinycbor: cbor_value_get_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614) · [LMX adapter: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)


<a id="method-capi_92141182197db987"></a>
## `cbor_value_get_half_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_half_float ( const CborValue * value , void * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_half_float`](../document.lm2#L15893):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
```

**Implementation in header:** [cbor.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:15886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15886)

Source: [cbor.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:15886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15886)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:602 (tinycbor: cbor_value_get_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602) · [LMX adapter: document.lm2:15886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15886)


<a id="method-capi_05129816d65d6dbc"></a>
## `cbor_value_get_half_float_as_float`

Retrieves the CBOR half-precision floating point (16-bit) value that \a value points to, converts it to the float and store it in `result.` If the iterator `value` does not point to a half-precision floating point value, the behavior is undefined, so checking with \ref cbor_value_get_type or with `cbor_value_is_half_float` is recommended.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@float` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_get_half_float_as_float ( const CborValue * value , float * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_half_float_as_float`](../document.lm2#L15971):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
```

<details>
<summary>Details from the library documentation</summary>

sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

</details>

**C implementation:** [cborparser_float.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-40)

Source: [cborparser_float.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-32) · [cbor.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-601) · [LMX adapter: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:601 (tinycbor: cbor_value_get_half_float_as_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-601) · [LMX adapter: document.lm2:15954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)


<a id="method-capi_0b05eaa3e1907afb"></a>
## `cbor_value_get_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int ( const CborValue * value , int * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_int`](../document.lm2#L15983):**

```lm2
document\binary\tinycbor\cbor_value_get_int(input_value input_result)
```

**Implementation in header:** [cbor.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15976)

Source: [cbor.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15976)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:441 (tinycbor: cbor_value_get_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441) · [LMX adapter: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15976)


<a id="method-capi_2094ede705034a7d"></a>
## `cbor_value_get_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int64 ( const CborValue * value , int64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_int64`](../document.lm2#L16004):**

```lm2
document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
```

**Implementation in header:** [cbor.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15997)

Source: [cbor.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15997)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:432 (tinycbor: cbor_value_get_int64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432) · [LMX adapter: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15997)


<a id="method-capi_0a8987391e21c175"></a>
## `cbor_value_get_int64_checked`

Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int64_checked ( const CborValue * value , int64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_int64_checked`](../document.lm2#L16013):**

```lm2
document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
```

<details>
<summary>Details from the library documentation</summary>

Unlike `cbor_value_get_int64`(), this function performs a check to see if the
stored integer fits in `result` without data loss. If the number is outside
the valid range for the data type, this function returns the recoverable
error CborErrorDataTooLarge. In that case, use either
cbor_value_get_uint64() (if the number is positive) or
cbor_value_get_raw_integer().

sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

</details>

**C implementation:** [cborparser.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-803)

Source: [cborparser.c:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-788) · [cbor.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-450) · [LMX adapter: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15997)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:450 (tinycbor: cbor_value_get_int64_checked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-450) · [LMX adapter: document.lm2:15997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15997)


<a id="method-capi_15184935148ab459"></a>
## `cbor_value_get_int_checked`

Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int_checked ( const CborValue * value , int * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_int_checked`](../document.lm2#L15992):**

```lm2
document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
```

<details>
<summary>Details from the library documentation</summary>

Unlike `cbor_value_get_int`(), this function performs a check to see if the
stored integer fits in `result` without data loss. If the number is outside
the valid range for the data type, this function returns the recoverable
error CborErrorDataTooLarge. In that case, use one of the other integer
functions to obtain the value.

sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64(),
cbor_value_get_uint64(), cbor_value_get_int64_checked(), cbor_value_get_raw_integer()

</details>

**C implementation:** [cborparser.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-843)

Source: [cborparser.c:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-828) · [cbor.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-451) · [LMX adapter: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15976)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:451 (tinycbor: cbor_value_get_int_checked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-451) · [LMX adapter: document.lm2:15976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15976)


<a id="method-capi_8136ee58bd80c5ba"></a>
## `cbor_value_get_map_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the number of key/value pairs in the CBOR map. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_map_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_map_length`](../document.lm2#L16095):**

```lm2
document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
```

**Implementation in header:** [cbor.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)

Source: [cbor.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:583 (tinycbor: cbor_value_get_map_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)


<a id="method-capi_50ebc140b4cc9e85"></a>
## `cbor_value_get_next_byte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `const: @uint8_t`.

```c
CBOR_INLINE_API const uint8_t * cbor_value_get_next_byte ( const CborValue * it )
```

**Native result:** `const uint8_t *`.

**Call shape [`cbor_value_get_next_byte`](../document.lm2#L16276):**

```lm2
document\binary\tinycbor\cbor_value_get_next_byte(input_it)
```

**Implementation in header:** [cbor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16271)

Source: [cbor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:362 (tinycbor: cbor_value_get_next_byte)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362) · [LMX adapter: document.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16271)


<a id="method-capi_70abbdab3e416886"></a>
## `cbor_value_get_raw_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@uint64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_raw_integer ( const CborValue * value , uint64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_raw_integer`](../document.lm2#L16113):**

```lm2
document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
```

**Implementation in header:** [cbor.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16106)

Source: [cbor.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:418 (tinycbor: cbor_value_get_raw_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418) · [LMX adapter: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16106)


<a id="method-capi_b5abf7e95ffd8633"></a>
## `cbor_value_get_simple_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_simple_type ( const CborValue * value , uint8_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_simple_type`](../document.lm2#L16131):**

```lm2
document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
```

**Implementation in header:** [cbor.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16124)

Source: [cbor.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:403 (tinycbor: cbor_value_get_simple_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403) · [LMX adapter: document.lm2:16124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16124)


<a id="method-capi_2346d1c8bc5f4324"></a>
## `cbor_value_get_string_chunk_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `len` | `@size_t` | Receives the decoded string or current string-chunk length in bytes. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_chunk_size ( const CborValue * value , size_t * len )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_string_chunk_size`](../document.lm2#L16069):**

```lm2
document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
```

**Implementation in header:** [cbor.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16062)

Source: [cbor.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16062)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:520 (tinycbor: cbor_value_get_string_chunk_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520) · [LMX adapter: document.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16062)


<a id="method-capi_c2df0e994bc29db2"></a>
## `cbor_value_get_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the decoded string or current string-chunk length in bytes. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_string_length`](../document.lm2#L16101):**

```lm2
document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
```

**Implementation in header:** [cbor.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)

Source: [cbor.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:473 (tinycbor: cbor_value_get_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473) · [LMX adapter: document.lm2:16073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16073)


<a id="method-capi_475fe9fe7f66dbfe"></a>
## `cbor_value_get_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@CborTag` | Receives the current CBOR semantic tag number. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_tag ( const CborValue * value , CborTag * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_tag`](../document.lm2#L15905):**

```lm2
document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
```

**Implementation in header:** [cbor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15898)

Source: [cbor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15898)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:459 (tinycbor: cbor_value_get_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459) · [LMX adapter: document.lm2:15898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15898)


<a id="method-capi_7bd60831b10373ad"></a>
## `cbor_value_get_text_string_chunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `bufferptr` | `const: @@char` | Receives the address of the current decoded string chunk within the encoded input. † |
| `len` | `@size_t` | Receives the size of the current string chunk in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_text_string_chunk ( const CborValue * value , const char * * bufferptr , size_t * len , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_text_string_chunk`](../document.lm2#L15831):**

```lm2
document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
```

**Implementation in header:** [cbor.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15820)

Source: [cbor.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15820)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:549 (tinycbor: cbor_value_get_text_string_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549) · [LMX adapter: document.lm2:15820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15820)


<a id="method-capi_e5c03f8959c5fb01"></a>
## `cbor_value_get_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborType`.

```c
CBOR_INLINE_API CborType cbor_value_get_type ( const CborValue * value )
```

**Native result:** `CborType`.

**Call shape [`cbor_value_get_type`](../document.lm2#L16299):**

```lm2
document\binary\tinycbor\cbor_value_get_type(input_value)
```

**Implementation in header:** [cbor.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16294)

Source: [cbor.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16294)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:381 (tinycbor: cbor_value_get_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381) · [LMX adapter: document.lm2:16294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16294)


<a id="method-capi_466b0b88fb304026"></a>
## `cbor_value_get_uint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@uint64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_uint64 ( const CborValue * value , uint64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_uint64`](../document.lm2#L16119):**

```lm2
document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
```

**Implementation in header:** [cbor.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16106)

Source: [cbor.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:425 (tinycbor: cbor_value_get_uint64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425) · [LMX adapter: document.lm2:16106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16106)


<a id="method-capi_8f3aa4c4a6a23c81"></a>
## `cbor_value_is_array`

Maps and arrays

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_array ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_array`](../document.lm2#L16309):**

```lm2
document\binary\tinycbor\cbor_value_is_array(input_value)
```

**Implementation in header:** [cbor.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-564) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:565 (tinycbor: cbor_value_is_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_2ac31514c16c4bb6"></a>
## `cbor_value_is_boolean`

Booleans

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_boolean ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_boolean`](../document.lm2#L16315):**

```lm2
document\binary\tinycbor\cbor_value_is_boolean(input_value)
```

**Implementation in header:** [cbor.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-390) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:391 (tinycbor: cbor_value_is_boolean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_a67b2cea9c83f642"></a>
## `cbor_value_is_byte_string`

Strings

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_byte_string ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_byte_string`](../document.lm2#L16321):**

```lm2
document\binary\tinycbor\cbor_value_is_byte_string(input_value)
```

**Implementation in header:** [cbor.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-467) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:468 (tinycbor: cbor_value_is_byte_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_3aa2c0b16a842617"></a>
## `cbor_value_is_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_container ( const CborValue * it )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_container`](../document.lm2#L16290):**

```lm2
document\binary\tinycbor\cbor_value_is_container(input_it)
```

**Implementation in header:** [cbor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367) · [LMX adapter: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16280)

Source: [cbor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367) · [LMX adapter: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:367 (tinycbor: cbor_value_is_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367) · [LMX adapter: document.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16280)


<a id="method-capi_32d87554f8cac0c0"></a>
## `cbor_value_is_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_double ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_double`](../document.lm2#L16326):**

```lm2
document\binary\tinycbor\cbor_value_is_double(input_value)
```

**Implementation in header:** [cbor.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:624 (tinycbor: cbor_value_is_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_f2ffd961da556af2"></a>
## `cbor_value_is_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_float ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_float`](../document.lm2#L16331):**

```lm2
document\binary\tinycbor\cbor_value_is_float(input_value)
```

**Implementation in header:** [cbor.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:612 (tinycbor: cbor_value_is_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_0f41aa2e09f7fe52"></a>
## `cbor_value_is_half_float`

Floating point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_half_float ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_half_float`](../document.lm2#L16337):**

```lm2
document\binary\tinycbor\cbor_value_is_half_float(input_value)
```

**Implementation in header:** [cbor.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-598) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:599 (tinycbor: cbor_value_is_half_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_774c9801f967b7b7"></a>
## `cbor_value_is_integer`

Integers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_integer ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_integer`](../document.lm2#L16343):**

```lm2
document\binary\tinycbor\cbor_value_is_integer(input_value)
```

**Implementation in header:** [cbor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-410) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:411 (tinycbor: cbor_value_is_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_c1957140e474c03a"></a>
## `cbor_value_is_length_known`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_length_known ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_length_known`](../document.lm2#L16348):**

```lm2
document\binary\tinycbor\cbor_value_is_length_known(input_value)
```

**Implementation in header:** [cbor.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:453 (tinycbor: cbor_value_is_length_known)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_abfe3251c653b054"></a>
## `cbor_value_is_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_map ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_map`](../document.lm2#L16353):**

```lm2
document\binary\tinycbor\cbor_value_is_map(input_value)
```

**Implementation in header:** [cbor.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:567 (tinycbor: cbor_value_is_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_21099cffbce46150"></a>
## `cbor_value_is_negative_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_negative_integer ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_negative_integer`](../document.lm2#L16358):**

```lm2
document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
```

**Implementation in header:** [cbor.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:415 (tinycbor: cbor_value_is_negative_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_af63011461e99dd4"></a>
## `cbor_value_is_null`

Null & undefined type

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_null ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_null`](../document.lm2#L16364):**

```lm2
document\binary\tinycbor\cbor_value_is_null(input_value)
```

**Implementation in header:** [cbor.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-384) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:385 (tinycbor: cbor_value_is_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_ebcbf7e0173784de"></a>
## `cbor_value_is_simple_type`

Simple types

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_simple_type ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_simple_type`](../document.lm2#L16370):**

```lm2
document\binary\tinycbor\cbor_value_is_simple_type(input_value)
```

**Implementation in header:** [cbor.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-400) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:401 (tinycbor: cbor_value_is_simple_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_71b4abcc695ccfdd"></a>
## `cbor_value_is_tag`

Tags

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_tag ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_tag`](../document.lm2#L16376):**

```lm2
document\binary\tinycbor\cbor_value_is_tag(input_value)
```

**Implementation in header:** [cbor.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-456) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303) · [cbor.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:457 (tinycbor: cbor_value_is_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_ca664bb3647a78a4"></a>
## `cbor_value_is_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_text_string ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_text_string`](../document.lm2#L16381):**

```lm2
document\binary\tinycbor\cbor_value_is_text_string(input_value)
```

**Implementation in header:** [cbor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:470 (tinycbor: cbor_value_is_text_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_c9809536c609ebe4"></a>
## `cbor_value_is_undefined`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_undefined ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_undefined`](../document.lm2#L16386):**

```lm2
document\binary\tinycbor\cbor_value_is_undefined(input_value)
```

**Implementation in header:** [cbor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:387 (tinycbor: cbor_value_is_undefined)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_a152960d8960cc9f"></a>
## `cbor_value_is_unsigned_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_unsigned_integer ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_unsigned_integer`](../document.lm2#L16391):**

```lm2
document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
```

**Implementation in header:** [cbor.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:413 (tinycbor: cbor_value_is_unsigned_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_e5d715e8e5b394f8"></a>
## `cbor_value_is_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_valid ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_valid`](../document.lm2#L16396):**

```lm2
document\binary\tinycbor\cbor_value_is_valid(input_value)
```

**Implementation in header:** [cbor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:379 (tinycbor: cbor_value_is_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_76f4677539275bad"></a>
## `cbor_value_leave_container`

Updates `it` to point to the next element after the container. The \a recursed object needs to point to the element obtained either by advancing the last element of the container (via cbor_value_advance(), cbor_value_advance_fixed(), a nested cbor_value_leave_container(), or the \c next pointer from cbor_value_copy_string() or cbor_value_dup_string()).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `recursed` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_leave_container ( CborValue * it , const CborValue * recursed )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_leave_container`](../document.lm2#L15762):**

```lm2
document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
```

<details>
<summary>Details from the library documentation</summary>

The `it` and `recursed` parameters must be the exact same as passed to
cbor_value_enter_container().

sa: cbor_value_enter_container(), cbor_value_at_end()

</details>

**C implementation:** [cborparser.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-618)

Source: [cborparser.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-606) · [cbor.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-370) · [LMX adapter: document.lm2:15751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15751)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:370 (tinycbor: cbor_value_leave_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-370) · [LMX adapter: document.lm2:15751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15751)


<a id="method-capi_1d91494299aeb24a"></a>
## `cbor_value_map_find_value`

Attempts to find the value in map `map` that corresponds to the text string entry `string.` If the iterator `value` does not point to a CBOR map, the behaviour is undefined, so checking with `cbor_value_get_type` or \ref cbor_value_is_map is recommended.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `map` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `string` | `const: @char` | Character data processed by this text operation. † |
| `element` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_map_find_value ( const CborValue * map , const char * string , CborValue * element )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_map_find_value`](../document.lm2#L15848):**

```lm2
document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
```

<details>
<summary>Details from the library documentation</summary>

If the item is found, it is stored in `element.` If no item is found
matching the key, then `element` will contain an element of type \ref
CborInvalidType. Matching is performed using
cbor_value_text_string_equals(), so tagged strings will also match.

This function has a time complexity of O(n) where n is the number of
elements in the map to be searched. In addition, this function is has O(n)
memory requirement based on the number of nested containers (maps or arrays)
found as elements of this map.

sa: cbor_value_is_valid(), cbor_value_text_string_equals(), cbor_value_advance()

</details>

**C implementation:** [cborparser.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1402)

Source: [cborparser.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1384) · [cbor.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-596) · [LMX adapter: document.lm2:15836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15836)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:596 (tinycbor: cbor_value_map_find_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-596) · [LMX adapter: document.lm2:15836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15836)


<a id="method-capi_fe7dea9d4c6a1870"></a>
## `cbor_value_reparse`

const uint8_t *cbor_value_get_next_byte(const CborValue *it)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_reparse ( CborValue * it )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_reparse`](../document.lm2#L16223):**

```lm2
document\binary\tinycbor\cbor_value_reparse(input_it)
```

<details>
<summary>Details from the library documentation</summary>

Returns a pointer to the next byte that would be decoded if this CborValue
object were advanced.

This function is useful if cbor_value_at_end() returns true for the
outermost CborValue: the pointer returned is the first byte of the data
remaining in the buffer, if any. Code can decide whether to begin decoding a
new CBOR data stream from this point, or parse some other data appended to
the same buffer.

This function may be used even after a parsing error. If that occurred,
then this function returns a pointer to where the parsing error occurred.
Note that the error recovery is not precise and the pointer may not indicate
the exact byte containing bad data.

This function makes sense only when using a linear buffer (that is, when the
parser is initialize by cbor_parser_init()). If using an external source,
this function may return garbage; instead, consult the external source itself
to find out more details about the presence of more data.

sa: cbor_value_at_end()

</details>

**C implementation:** [cborparser.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-397)

Source: [cborparser.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-372) · [cbor.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-364) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:364 (tinycbor: cbor_value_reparse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-364) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)


<a id="method-capi_87b6c7149ae690cc"></a>
## `cbor_value_skip_tag`

Advances the CBOR value `it` until it no longer points to a tag. If `it` is already not pointing to a tag, then this function returns it unchanged.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_skip_tag ( CborValue * it )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_skip_tag`](../document.lm2#L16230):**

```lm2
document\binary\tinycbor\cbor_value_skip_tag(input_it)
```

<details>
<summary>Details from the library documentation</summary>

This function does not run in constant time: it will run on O(n) for n being
the number of tags. It does use constant memory (O(1) memory requirements).

sa: cbor_value_advance_fixed(), cbor_value_advance()

</details>

**C implementation:** [cborparser.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-542)

Source: [cborparser.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-533) · [cbor.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-465) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:465 (tinycbor: cbor_value_skip_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-465) · [LMX adapter: document.lm2:16201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16201)


<a id="method-capi_015f229ff25f7b26"></a>
## `cbor_value_string_iteration_at_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_string_iteration_at_end ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_string_iteration_at_end`](../document.lm2#L16401):**

```lm2
document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
```

**Implementation in header:** [cbor.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

Source: [cbor.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:526 (tinycbor: cbor_value_string_iteration_at_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526) · [LMX adapter: document.lm2:16303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16303)


<a id="method-capi_71903a288229a3c0"></a>
## `cbor_value_text_string_equals`

Compares the entry `value` with the string `string` and stores the result in `result.` If the value is different from `string` `result` will contain `false.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `string` | `const: @char` | Character data processed by this text operation. † |
| `result` | `@native_bool` | Receives whether the decoded text string equals the comparison string. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_text_string_equals ( const CborValue * value , const char * string , bool * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_text_string_equals`](../document.lm2#L15864):**

```lm2
document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
```

<details>
<summary>Details from the library documentation</summary>

The entry at `value` may be a tagged string. If `value` is not a string or
a tagged string, the comparison result will be false.

CBOR requires text strings to be encoded in UTF-8, but this function does
not validate either the strings in the stream or the string `string` to be
matched. Moreover, comparison is done on strict codepoint comparison,
without any Unicode normalization.

This function may not run in constant time (it will run in O(n) time on the
number of chunks). It requires constant memory (O(1)).

sa: cbor_value_skip_tag(), cbor_value_copy_text_string()

</details>

**C implementation:** [cborparser.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1314)

Source: [cborparser.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1296) · [cbor.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-562) · [LMX adapter: document.lm2:15853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15853) · [cborparser.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:562 (tinycbor: cbor_value_text_string_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-562) · [LMX adapter: document.lm2:15853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15853)


<a id="method-capi_49b1d2618442d29d"></a>
## `cbor_value_to_pretty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@FILE` | C file stream used by the operation. † |
| `value` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_to_pretty ( FILE * out , const CborValue * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_to_pretty`](../document.lm2#L15803):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
```

**Implementation in header:** [cbor.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712) · [LMX adapter: document.lm2:15796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15796)

Source: [cbor.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712) · [LMX adapter: document.lm2:15796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15796)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:712 (tinycbor: cbor_value_to_pretty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712) · [LMX adapter: document.lm2:15796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15796)


<a id="method-capi_e28bd8f6a1c33db7"></a>
## `cbor_value_to_pretty_advance`

Converts the current CBOR type pointed to by `value` to its textual representation and writes it to the `out` stream. If an error occurs, this function returns an error code similar to CborParsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@FILE` | C file stream used by the operation. † |
| `value` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_advance ( FILE * out , CborValue * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_to_pretty_advance`](../document.lm2#L15776):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
```

<details>
<summary>Details from the library documentation</summary>

If no error ocurred, this function advances `value` to the next element.
Often, concatenating the text representation of multiple elements can be
done by appending a comma to the output stream in between calls to this
function.

sa: cbor_value_to_pretty(), cbor_value_to_pretty_stream(), cbor_value_to_json_advance()

</details>

**C implementation:** [cborpretty_stdio.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-63)

Source: [cborpretty_stdio.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-51) · [cbor.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-711) · [LMX adapter: document.lm2:15767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:711 (tinycbor: cbor_value_to_pretty_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-711) · [LMX adapter: document.lm2:15767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15767)


<a id="method-capi_4a8e7fb84e3628b4"></a>
## `cbor_value_to_pretty_advance_flags`

The following API requires a hosted C implementation (uses FILE*)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@FILE` | C file stream used by the operation. † |
| `value` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `flags` | `int` | Formatting options for the human-readable CBOR rendering. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_advance_flags ( FILE * out , CborValue * value , int flags )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_to_pretty_advance_flags`](../document.lm2#L15791):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
```

<details>
<summary>Details from the library documentation</summary>

Converts the current CBOR type pointed to by `value` to its textual
representation and writes it to the `out` stream. If an error occurs, this
function returns an error code similar to CborParsing.

The textual representation can be controlled by the `flags` parameter (see
CborPrettyFlags for more information).

If no error ocurred, this function advances `value` to the next element.
Often, concatenating the text representation of multiple elements can be
done by appending a comma to the output stream in between calls to this
function.

sa: cbor_value_to_pretty_stream(), cbor_value_to_pretty(), cbor_value_to_json_advance()

</details>

**C implementation:** [cborpretty_stdio.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-83)

Source: [cborpretty_stdio.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-68) · [cbor.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-708) · [LMX adapter: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15781) · [cbor.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-710) · [LMX adapter: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15781) · [cborpretty_stdio.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-68) · [cbor.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-708) · [LMX adapter: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15781)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:710 (tinycbor: cbor_value_to_pretty_advance_flags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-710) · [LMX adapter: document.lm2:15781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15781)


<a id="method-capi_2074081b3bf81f81"></a>
## `cbor_value_to_pretty_stream`

Converts the current CBOR type pointed by `value` to its textual representation and writes it to the stream by calling the `streamFunction.` If an error occurs, this function returns an error code similar to CborParsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `streamFunction` | `CborStreamFunction` | Output callback receiving fragments of the human-readable CBOR representation. † |
| `token` | `@` | Application context passed to the custom CBOR reader, writer or presentation callback selected by this operation. † |
| `value` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `flags` | `int` | Formatting options for the human-readable CBOR rendering. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_stream ( CborStreamFunction streamFunction , void * token , CborValue * value , int flags )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_to_pretty_stream`](../document.lm2#L15439):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
```

<details>
<summary>Details from the library documentation</summary>

The textual representation can be controlled by the `flags` parameter (see
CborPrettyFlags for more information).

If no error ocurred, this function advances `value` to the next element.
Often, concatenating the text representation of multiple elements can be
done by appending a comma to the output stream in between calls to this
function.

The `streamFunction` function will be called with the `token` value as the
first parameter and a printf-style format string as the second, with a variable
number of further parameters.

sa: cbor_value_to_pretty(), cbor_value_to_json_advance()

</details>

**C implementation:** [cborpretty.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-578)

Source: [cborpretty.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-558) · [cbor.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-706) · [LMX adapter: document.lm2:15424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15424) · [cborpretty.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-558)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:706 (tinycbor: cbor_value_to_pretty_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-706) · [LMX adapter: document.lm2:15424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15424)


<a id="method-capi_d1d1b3736292a29c"></a>
## `cbor_value_validate`

Performs a full validation, controlled by the `flags` options, of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no errors will appear during parsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `flags` | `uint32_t` | CBOR validation checks and restrictions to apply to the encoded item. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_validate ( const CborValue * it , uint32_t flags )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_validate`](../document.lm2#L16163):**

```lm2
document\binary\tinycbor\cbor_value_validate(input_it input_flags)
```

<details>
<summary>Details from the library documentation</summary>

If `flags` is CborValidateBasic, the result should be the same as
cbor_value_validate_basic().

This function has the same timing and memory requirements as
cbor_value_advance() and cbor_value_validate_basic().

sa: CborValidationFlags, cbor_value_validate_basic(), cbor_value_advance()

</details>

**C implementation:** [cborvalidation.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-640)

Source: [cborvalidation.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-626) · [cbor.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-680) · [LMX adapter: document.lm2:16153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16153) · [cborvalidation.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:680 (tinycbor: cbor_value_validate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-680) · [LMX adapter: document.lm2:16153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16153)


<a id="method-capi_f6842a0b06e031f2"></a>
## `cbor_value_validate_basic`

Performs a basic validation of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no other errors will appear during parsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `const: @CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_validate_basic ( const CborValue * it )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_validate_basic`](../document.lm2#L16267):**

```lm2
document\binary\tinycbor\cbor_value_validate_basic(input_it)
```

<details>
<summary>Details from the library documentation</summary>

A basic validation checks for:
- absence of undefined additional information bytes;
- well-formedness of all numbers, lengths, and simple values;
- string contents match reported sizes;
- arrays and maps contain the number of elements they are reported to have;

For further checks, see cbor_value_validate().

This function has the same timing and memory requirements as
cbor_value_advance().

sa: cbor_value_validate(), cbor_value_advance()

</details>

**C implementation:** [cborparser.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-433)

Source: [cborparser.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-414) · [cbor.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-358) · [LMX adapter: document.lm2:16259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16259)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:358 (tinycbor: cbor_value_validate_basic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-358) · [LMX adapter: document.lm2:16259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16259)
