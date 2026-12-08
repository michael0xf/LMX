# storage_extra:tinycbor — method reference

Pinned source version: `CMake project 7.2, library VERSION 0.7.2; pinned snapshot`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`cbor_encode_boolean`](../document.lm2#L15442):**

```lm2
document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-255)

Source: [cbor.h:255](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L255)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L255)


<a id="method-capi_9897ab74852ae1c3"></a>
## `cbor_encode_byte_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `string` | `const_uint8_t_ptr` | Source bytes to encode as a CBOR byte string. † |
| `length` | `size_t` | Length in bytes of the supplied string or encoded data. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_byte_string ( CborEncoder * encoder , const uint8_t * string , size_t length )
```

Appends the byte string `string` of length `length` to the CBOR stream provided by `encoder.` CBOR byte strings are arbitrary raw data.

**Native result:** `CborError`.

sa: cbor_encode_text_stringz, cbor_encode_text_string

**Call shape [`cbor_encode_byte_string`](../document.lm2#L15375):**

```lm2
document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-463)

Source: [cborencoder.c:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L457) · [cbor.h:251](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L251) · [cborencoder.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L251)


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

**Call shape [`cbor_encode_double`](../document.lm2#L15399):**

```lm2
document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-267)

Source: [cbor.h:267](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L267)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L267)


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

**Call shape [`cbor_encode_float`](../document.lm2#L15411):**

```lm2
document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-265)

Source: [cbor.h:265](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L265)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L265)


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

**Call shape [`cbor_encode_float_as_half_float`](../document.lm2#L15417):**

```lm2
document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder_float.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=en#line-32)

Source: [cbor.h:264](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_float_as_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L264)


<a id="method-capi_7a72603aae96a3cf"></a>
## `cbor_encode_floating_point`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `fpType` | `CborType` | CBOR floating-point width/type used to interpret and encode the supplied numeric bytes. † |
| `value` | `const_void_ptr` | Address of the floating-point representation to encode, with the width selected by this operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_floating_point ( CborEncoder * encoder , CborType fpType , const void * value )
```

Appends the floating-point value of type `fpType` and pointed to by \a value to the CBOR stream provided by `encoder.` The value of `fpType` must be one of CborHalfFloatType, CborFloatType or CborDoubleType, otherwise the behavior of this function is undefined.

This function is useful for code that needs to pass through floating point
values but does not wish to have the actual floating-point code.

**Native result:** `CborError`.

sa: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

**Call shape [`cbor_encode_floating_point`](../document.lm2#L15314):**

```lm2
document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-409)

Source: [cborencoder.c:398](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L398) · [cbor.h:252](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L252) · [cborencoder.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_floating_point](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L252)


<a id="method-capi_516d0e40f68be172"></a>
## `cbor_encode_half_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `const_void_ptr` | Address of the floating-point representation to encode, with the width selected by this operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_half_float ( CborEncoder * encoder , const void * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_half_float`](../document.lm2#L15387):**

```lm2
document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-262)

Source: [cbor.h:262](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L262)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L262)


<a id="method-capi_870a3e6cf75adef5"></a>
## `cbor_encode_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `int64_t` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_int ( CborEncoder * encoder , int64_t value )
```

Appends the signed 64-bit integer `value` to the CBOR stream provided by encoder.

**Native result:** `CborError`.

sa: cbor_encode_negative_int, cbor_encode_uint

**Call shape [`cbor_encode_int`](../document.lm2#L15430):**

```lm2
document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-372)

Source: [cborencoder.c:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L366) · [cbor.h:244](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L244) · [cborencoder.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L244)


<a id="method-capi_804ef0db8e4520bf"></a>
## `cbor_encode_negative_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `absolute_value` | `uint64_t` | Magnitude of the negative integer to encode; zero denotes the special magnitude 2^64. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_negative_int ( CborEncoder * encoder , uint64_t absolute_value )
```

Appends the negative 64-bit integer whose absolute value is \a absolute_value to the CBOR stream provided by `encoder.`

If the value `absolute_value` is zero, this function encodes -2^64.

**Native result:** `CborError`.

sa: cbor_encode_uint, cbor_encode_int

**Call shape [`cbor_encode_negative_int`](../document.lm2#L15529):**

```lm2
document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-361)

Source: [cborencoder.c:353](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L353) · [cbor.h:245](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L245) · [cborencoder.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L353)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_negative_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L245)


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

**Call shape [`cbor_encode_null`](../document.lm2#L15994):**

```lm2
document\binary\tinycbor\cbor_encode_null(input_encoder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-257)

Source: [cbor.h:257](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L257)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_null](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L257)


<a id="method-capi_19d3364e050caf23"></a>
## `cbor_encode_raw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `raw` | `const_uint8_t_ptr` | Already encoded CBOR bytes to append to the output stream. † |
| `length` | `size_t` | Length in bytes of the supplied string or encoded data. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_raw ( CborEncoder * encoder , const uint8_t * raw , size_t length )
```

Puts the data of length `length` in `raw` into to the encoding buffer of \a encoder. This function can be used if you have stored CBOR encoded data and want to push it to your current encoding buffer. Be aware, you are responsible for the data in `raw` is valid and that the validity of the resulting stream after this operation remains valid.

**Native result:** `CborError`.

sa: CborError cbor_encode_byte_string

**Call shape [`cbor_encode_raw`](../document.lm2#L15360):**

```lm2
document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-489)

Source: [cborencoder.c:480](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L480) · [cbor.h:253](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L253) · [cborencoder.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_raw](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L253)


<a id="method-capi_f09bcc52bab29783"></a>
## `cbor_encode_simple_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `uint8_t` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_simple_value ( CborEncoder * encoder , uint8_t value )
```

Appends the CBOR Simple Type of value `value` to the CBOR stream provided by encoder.

This function may return error CborErrorIllegalSimpleType if the `value`
variable contains a number that is not a valid simple type.

**Native result:** `CborError`.

**Call shape [`cbor_encode_simple_value`](../document.lm2#L15554):**

```lm2
document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-388)

Source: [cborencoder.c:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L381) · [cbor.h:246](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L246) · [cborencoder.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_simple_value](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L246)


<a id="method-capi_3c731a0a6687cfab"></a>
## `cbor_encode_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `tag` | `CborTag` | CBOR semantic tag number to emit before the tagged item. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_tag ( CborEncoder * encoder , CborTag tag )
```

Appends the CBOR tag `tag` to the CBOR stream provided by `encoder.`

**Native result:** `CborError`.

sa: CborTag

**Call shape [`cbor_encode_tag`](../document.lm2#L15297):**

```lm2
document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-432)

Source: [cborencoder.c:427](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L427) · [cbor.h:247](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L247) · [cborencoder.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L427)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L247)


<a id="method-capi_0a4e4e1df444fd28"></a>
## `cbor_encode_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `string` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `size_t` | Length in bytes of the supplied string or encoded data. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_text_string ( CborEncoder * encoder , const char * string , size_t length )
```

Appends the text string `string` of length `length` to the CBOR stream provided by `encoder.` CBOR requires that `string` be valid UTF-8, but TinyCBOR makes no verification of correctness.

**Native result:** `CborError`.

sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

**Call shape [`cbor_encode_text_string`](../document.lm2#L15342):**

```lm2
document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-475)

Source: [cborencoder.c:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L468) · [cbor.h:248](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L248) · [cborencoder.c:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L468)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L248)


<a id="method-capi_2c514d2518f2afbb"></a>
## `cbor_encode_text_stringz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `string` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_encode_text_stringz ( CborEncoder * encoder , const char * string )
```

**Native result:** `CborError`.

**Call shape [`cbor_encode_text_stringz`](../document.lm2#L15326):**

```lm2
document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-249)

Source: [cbor.h:249](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_text_stringz](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L249)


<a id="method-capi_0b001572144f2387"></a>
## `cbor_encode_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `value` | `uint64_t` | Scalar value to serialize as the CBOR type selected by this encoder operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encode_uint ( CborEncoder * encoder , uint64_t value )
```

Appends the unsigned 64-bit integer `value` to the CBOR stream provided by encoder.

**Native result:** `CborError`.

sa: cbor_encode_negative_int, cbor_encode_int

**Call shape [`cbor_encode_uint`](../document.lm2#L15541):**

```lm2
document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-348)

Source: [cborencoder.c:342](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L342) · [cbor.h:243](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L243) · [cborencoder.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L342)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_uint](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L243)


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

**Call shape [`cbor_encode_undefined`](../document.lm2#L15999):**

```lm2
document\binary\tinycbor\cbor_encode_undefined(input_encoder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-259)

Source: [cbor.h:259](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L259)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encode_undefined](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L259)


<a id="method-capi_ff38cfdaaceea25a"></a>
## `cbor_encoder_close_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `containerEncoder` | `@const_CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

Closes the CBOR container (array or map) provided by `containerEncoder` and updates the CBOR stream provided by `encoder.` Both parameters must be the same as were passed to cbor_encoder_create_array() or cbor_encoder_create_map().

Since version 0.5, this function verifies that the number of items (or pairs
of items, in the case of a map) was correct. It is no longer necessary to call
cbor_encoder_close_container_checked() instead.

**Native result:** `CborError`.

sa: cbor_encoder_create_array(), cbor_encoder_create_map()

**Call shape [`cbor_encoder_close_container`](../document.lm2#L15492):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-580)

Source: [cborencoder.c:568](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L568) · [cbor.h:272](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L272)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_close_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L272)


<a id="method-capi_3be371876f420812"></a>
## `cbor_encoder_close_container_checked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parentEncoder` | `@CborEncoder` | CBOR encoder state for writing values and containers. † |
| `containerEncoder` | `@const_CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_encoder_close_container_checked ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )
```

**Native result:** `CborError`.

deprecated:

Closes the CBOR container (array or map) provided by `containerEncoder` and
updates the CBOR stream provided by `encoder.` Both parameters must be the
same as were passed to cbor_encoder_create_array() or
cbor_encoder_create_map().

Prior to version 0.5, cbor_encoder_close_container() did not check the
number of items added. Since that version, it does and now
cbor_encoder_close_container_checked() is no longer needed.

sa: cbor_encoder_create_array(), cbor_encoder_create_map()

**Call shape [`cbor_encoder_close_container_checked`](../document.lm2#L15498):**

```lm2
document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder_close_container_checked.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=en#line-48)

Source: [cborencoder_close_container_checked.c:34](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder_close_container_checked.c#L34) · [cbor.h:273](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L273)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_close_container_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L273)


<a id="method-capi_b6416bcee224a875"></a>
## `cbor_encoder_create_array`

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

Creates a CBOR array in the CBOR stream provided by `parentEncoder` and initializes `arrayEncoder` so that items can be added to the array using the CborEncoder functions. The array must be terminated by calling either cbor_encoder_close_container() or cbor_encoder_close_container_checked() with the same `encoder` and `arrayEncoder` parameters.

The number of items inserted into the array must be exactly `length` items,
otherwise the stream is invalid. If the number of items is not known when
creating the array, the constant `CborIndefiniteLength` may be passed as
length instead, and an indefinite length array is created.

**Native result:** `CborError`.

sa: cbor_encoder_create_map

**Call shape [`cbor_encoder_create_array`](../document.lm2#L15460):**

```lm2
document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-537)

Source: [cborencoder.c:523](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L523) · [cbor.h:270](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L270) · [cborencoder.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_create_array](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L270)


<a id="method-capi_51dca7d4afcb8b06"></a>
## `cbor_encoder_create_map`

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

Creates a CBOR map in the CBOR stream provided by `parentEncoder` and initializes `mapEncoder` so that items can be added to the map using the CborEncoder functions. The map must be terminated by calling either cbor_encoder_close_container() or cbor_encoder_close_container_checked() with the same `encoder` and `mapEncoder` parameters.

The number of pair of items inserted into the map must be exactly `length`
items, otherwise the stream is invalid. If the number is not known
when creating the map, the constant `CborIndefiniteLength` may be passed as
length instead, and an indefinite length map is created.

Implementation limitation:  TinyCBOR cannot encode more than SIZE_MAX/2
key-value pairs in the stream. If the length `length` is larger than this
value (and is not `CborIndefiniteLength`), this function returns error
CborErrorDataTooLarge.

**Native result:** `CborError`.

sa: cbor_encoder_create_array

**Call shape [`cbor_encoder_create_map`](../document.lm2#L15477):**

```lm2
document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-561)

Source: [cborencoder.c:542](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L542) · [cbor.h:271](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L271) · [cborencoder.c:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L542)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_create_map](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L271)


<a id="method-capi_b4614a8ac8da2f6c"></a>
## `cbor_encoder_get_buffer_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@const_CborEncoder` | CBOR encoder state for writing values and containers. † |
| `buffer` | `const_uint8_t_ptr` | Start of the destination CBOR encoding buffer. † |

**LMX result type:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_buffer_size ( const CborEncoder * encoder , const uint8_t * buffer )
```

**Native result:** `size_t`.

**Call shape [`cbor_encoder_get_buffer_size`](../document.lm2#L15623):**

```lm2
document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-280)

Source: [cbor.h:280](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_get_buffer_size](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L280)


<a id="method-capi_a902960495df5f9d"></a>
## `cbor_encoder_get_extra_bytes_needed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoder` | `@const_CborEncoder` | CBOR encoder state for writing values and containers. † |

**LMX result type:** `size_t`.

```c
CBOR_INLINE_API size_t cbor_encoder_get_extra_bytes_needed ( const CborEncoder * encoder )
```

**Native result:** `size_t`.

**Call shape [`cbor_encoder_get_extra_bytes_needed`](../document.lm2#L16057):**

```lm2
document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-285)

Source: [cbor.h:285](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_get_extra_bytes_needed](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L285)


<a id="method-capi_1cbc8a834cc08c9e"></a>
## `cbor_encoder_init`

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

Initializes a CborEncoder structure `encoder` by pointing it to buffer \a buffer of size `size.` The `flags` field is currently unused and must be zero.

**Native result:** `void`.

**Call shape [`cbor_encoder_init`](../document.lm2#L15515):**

```lm2
document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-195)

Source: [cborencoder.c:190](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L190) · [cbor.h:241](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L241) · [cborencoder.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_init](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L241)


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

**Call shape [`cbor_encoder_init_writer`](../document.lm2#L15284):**

```lm2
document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborencoder.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=en#line-203)

Source: [cbor.h:242](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L242) · [cborencoder.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L203)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_encoder_init_writer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L242)


<a id="method-capi_af53907239dc3b15"></a>
## `cbor_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `CborError` | CBOR error code whose explanatory text is requested. † |

**LMX result type:** `const_char_ptr`.

```c
CBOR_API const char * cbor_error_string ( CborError error )
```

**Native result:** `const char *`.

**Call shape [`cbor_error_string`](../document.lm2#L15153):**

```lm2
document\binary\tinycbor\cbor_error_string(input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborerrorstrings.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborerrorstrings.c&lang=en#line-80)

Source: [cbor.h:206](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L206)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_error_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L206)


<a id="method-capi_7bc3525d35c88fd2"></a>
## `cbor_parser_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_uint8_t_ptr` | Encoded CBOR byte stream to parse. † |
| `size` | `size_t` | Number of available encoded CBOR bytes. † |
| `flags` | `uint32_t` | CBOR parser global flags controlling decoding. † |
| `parser` | `@CborParser` | Parser state for the encoded CBOR document. † |
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_parser_init ( const uint8_t * buffer , size_t size , uint32_t flags , CborParser * parser , CborValue * it )
```

Initializes the CBOR parser for parsing `size` bytes beginning at \a buffer. Parsing will use flags set in `flags.` The iterator to the first element is returned in `it.`

The `parser` structure needs to remain valid throughout the decoding
process. It is not thread-safe to share one CborParser among multiple
threads iterating at the same time, but the object can be copied so multiple
threads can iterate.

**Native result:** `CborError`.

**Call shape [`cbor_parser_init`](../document.lm2#L15271):**

```lm2
document\binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-336)

Source: [cborparser.c:326](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L326) · [cbor.h:355](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L355) · [cborparser.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborparser.c#L326)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_parser_init](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L355)


<a id="method-capi_f644a2459f438ebc"></a>
## `cbor_parser_init_reader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ops` | `@const_struct_CborParserOperations` | Custom input-operation table used by the CBOR parser to obtain encoded bytes. † |
| `parser` | `@CborParser` | Parser state for the encoded CBOR document. † |
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `token` | `@` | Application context passed to the custom CBOR reader, writer or presentation callback selected by this operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_parser_init_reader ( const struct CborParserOperations * ops , CborParser * parser , CborValue * it , void * token )
```

**Native result:** `CborError`.

**Call shape [`cbor_parser_init_reader`](../document.lm2#L15984):**

```lm2
document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-348)

Source: [cbor.h:356](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_parser_init_reader](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L356)


<a id="method-capi_2937b388cc5104b3"></a>
## `cbor_value_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_advance ( CborValue * it )
```

Advances the CBOR value `it` by one element, skipping over containers. Unlike cbor_value_advance_fixed(), this function can be called on a CBOR value of any type. However, if the type is a container (map or array) or a string with a chunked payload, this function will not run in constant time and will recurse into itself (it will run on O(n) time for the number of elements or chunks and will use O(n) memory for the number of nested containers).

The number of recursions can be limited at compile time to avoid stack
exhaustion in constrained systems.

**Native result:** `CborError`.

sa: cbor_value_at_end(), cbor_value_advance_fixed(), cbor_value_enter_container(), cbor_value_leave_container()

**Call shape [`cbor_value_advance`](../document.lm2#L16013):**

```lm2
document\binary\tinycbor\cbor_value_advance(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-506)

Source: [cborparser.c:492](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L492) · [cbor.h:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_advance](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)


<a id="method-capi_784ecb09187f3ec5"></a>
## `cbor_value_advance_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_advance_fixed ( CborValue * it )
```

Advances the CBOR value `it` by one fixed-size position. Fixed-size types are: integers, tags, simple types (including boolean, null and undefined values) and floating point types.

If the type is not of fixed size, this function has undefined behavior. Code
must be sure that the current type is one of the fixed-size types before
calling this function. This function is provided because it can guarantee
that it runs in constant time (O(1)).

If the caller is not able to determine whether the type is fixed or not, code
can use the cbor_value_advance() function instead.

**Native result:** `CborError`.

sa: cbor_value_at_end(), cbor_value_advance(), cbor_value_enter_container(), cbor_value_leave_container()

**Call shape [`cbor_value_advance_fixed`](../document.lm2#L16020):**

```lm2
document\binary\tinycbor\cbor_value_advance_fixed(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-454)

Source: [cborparser.c:439](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L439) · [cbor.h:365](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_advance_fixed](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)


<a id="method-capi_1af0653482f65322"></a>
## `cbor_value_at_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_at_end ( const CborValue * it )
```

**Native result:** `bool`.

**Call shape [`cbor_value_at_end`](../document.lm2#L16088):**

```lm2
document\binary\tinycbor\cbor_value_at_end(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360)

Source: [cbor.h:360](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_at_end](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)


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

**Call shape [`cbor_value_begin_string_iteration`](../document.lm2#L16042):**

```lm2
document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533)

Source: [cbor.h:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_begin_string_iteration](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)


<a id="method-capi_096c8c82958c03c6"></a>
## `cbor_value_calculate_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the decoded string or current string-chunk length in bytes. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_calculate_string_length ( const CborValue * value , size_t * length )
```

Calculates the length of the byte or text string that `value` points to and stores it in `len.` If the iterator `value` does not point to a text string or a byte string, the behaviour is undefined, so checking with \ref cbor_value_get_type, with `cbor_value_is_text_string` or \ref cbor_value_is_byte_string is recommended.

This function is different from cbor_value_get_string_length() in that it
calculates the length even for strings sent in chunks. For that reason, this
function may not run in constant time (it will run in O(n) time on the
number of chunks). It does use constant memory (O(1)).

**Native result:** `CborError`.

note: On 32-bit platforms, this function will return error condition of \ref
CborErrorDataTooLarge if the stream indicates a length that is too big to
fit in 32-bit.

sa: cbor_value_get_string_length(), cbor_value_copy_text_string(), cbor_value_copy_byte_string(), cbor_value_is_length_known()

**Call shape [`cbor_value_calculate_string_length`](../document.lm2#L15889):**

```lm2
document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-954)

Source: [cborparser.c:936](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L936) · [cbor.h:491](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491) · [cborparser.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborparser.c#L936)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_calculate_string_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491)


<a id="method-capi_05cab97bd7031e86"></a>
## `cbor_value_copy_byte_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@uint8_t` | Destination buffer receiving the decoded string contents. † |
| `buflen` | `@size_t` | On entry, destination capacity in bytes; receives the string length required or copied by the operation. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_byte_string ( const CborValue * value , uint8_t * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_copy_byte_string`](../document.lm2#L15953):**

```lm2
document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499)

Source: [cbor.h:499](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_copy_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)


<a id="method-capi_d0c93f6cd720fd8a"></a>
## `cbor_value_copy_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@char` | Destination buffer receiving the decoded string contents. † |
| `buflen` | `@size_t` | On entry, destination capacity in bytes; receives the string length required or copied by the operation. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_copy_text_string ( const CborValue * value , char * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_copy_text_string`](../document.lm2#L15743):**

```lm2
document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493)

Source: [cbor.h:493](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_copy_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)


<a id="method-capi_e9508f1d1f19ca9e"></a>
## `cbor_value_dup_byte_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@@uint8_t` | Receives the newly allocated copy of the decoded string. † |
| `buflen` | `@size_t` | Receives the length of the duplicated string in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_byte_string ( const CborValue * value , uint8_t * * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_dup_byte_string`](../document.lm2#L15863):**

```lm2
document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512)

Source: [cbor.h:512](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_dup_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)


<a id="method-capi_02b53f8dda3c1959"></a>
## `cbor_value_dup_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `buffer` | `@@char` | Receives the newly allocated copy of the decoded string. † |
| `buflen` | `@size_t` | Receives the length of the duplicated string in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_dup_text_string ( const CborValue * value , char * * buffer , size_t * buflen , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_dup_text_string`](../document.lm2#L15847):**

```lm2
document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506)

Source: [cbor.h:506](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_dup_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)


<a id="method-capi_2c632f573490ee80"></a>
## `cbor_value_enter_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `recursed` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_enter_container ( const CborValue * it , CborValue * recursed )
```

Creates a CborValue iterator pointing to the first element of the container represented by `it` and saves it in `recursed.` The `it` container object needs to be kept and passed again to cbor_value_leave_container() in order to continue iterating past this container.

The `it` CborValue iterator must point to a container.

**Native result:** `CborError`.

sa: cbor_value_is_container(), cbor_value_leave_container(), cbor_value_advance()

**Call shape [`cbor_value_enter_container`](../document.lm2#L15727):**

```lm2
document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-569)

Source: [cborparser.c:559](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L559) · [cbor.h:369](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_enter_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)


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

**Call shape [`cbor_value_finish_string_iteration`](../document.lm2#L16047):**

```lm2
document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-541)

Source: [cbor.h:541](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L541)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_finish_string_iteration](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L541)


<a id="method-capi_f3637be11f866796"></a>
## `cbor_value_get_array_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the number of items in the CBOR array. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_array_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_array_length`](../document.lm2#L15895):**

```lm2
document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-570)

Source: [cbor.h:570](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_array_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L570)


<a id="method-capi_a607f29694608a30"></a>
## `cbor_value_get_boolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@native_bool` | Receives the decoded Boolean value. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_boolean ( const CborValue * value , bool * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_boolean`](../document.lm2#L15831):**

```lm2
document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-393)

Source: [cbor.h:393](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L393)


<a id="method-capi_745d8feb8134ec17"></a>
## `cbor_value_get_byte_string_chunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `bufferptr` | `const_uint8_t_ptr_ptr` | Receives the address of the current decoded string chunk within the encoded input. † |
| `len` | `@size_t` | Receives the size of the current string chunk in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_byte_string_chunk ( const CborValue * value , const uint8_t * * bufferptr , size_t * len , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_byte_string_chunk`](../document.lm2#L15688):**

```lm2
document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-555)

Source: [cbor.h:555](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_byte_string_chunk](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L555)


<a id="method-capi_f4720e281781dbf1"></a>
## `cbor_value_get_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@double` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_double ( const CborValue * value , double * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_double`](../document.lm2#L15755):**

```lm2
document\binary\tinycbor\cbor_value_get_double(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-626)

Source: [cbor.h:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L626)


<a id="method-capi_b567ed393663c1b9"></a>
## `cbor_value_get_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@float` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_float ( const CborValue * value , float * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_float`](../document.lm2#L15767):**

```lm2
document\binary\tinycbor\cbor_value_get_float(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-614)

Source: [cbor.h:614](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L614)


<a id="method-capi_92141182197db987"></a>
## `cbor_value_get_half_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_half_float ( const CborValue * value , void * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_half_float`](../document.lm2#L15700):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-602)

Source: [cbor.h:602](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L602)


<a id="method-capi_05129816d65d6dbc"></a>
## `cbor_value_get_half_float_as_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@float` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_get_half_float_as_float ( const CborValue * value , float * result )
```

Retrieves the CBOR half-precision floating point (16-bit) value that \a value points to, converts it to the float and store it in `result.` If the iterator `value` does not point to a half-precision floating point value, the behavior is undefined, so checking with \ref cbor_value_get_type or with `cbor_value_is_half_float` is recommended.

**Native result:** `CborError`.

sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

**Call shape [`cbor_value_get_half_float_as_float`](../document.lm2#L15777):**

```lm2
document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser_float.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=en#line-40)

Source: [cborparser_float.c:32](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser_float.c#L32) · [cbor.h:601](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_half_float_as_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L601)


<a id="method-capi_0b05eaa3e1907afb"></a>
## `cbor_value_get_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int ( const CborValue * value , int * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_int`](../document.lm2#L15789):**

```lm2
document\binary\tinycbor\cbor_value_get_int(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-441)

Source: [cbor.h:441](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L441)


<a id="method-capi_2094ede705034a7d"></a>
## `cbor_value_get_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_int64 ( const CborValue * value , int64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_int64`](../document.lm2#L15810):**

```lm2
document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-432)

Source: [cbor.h:432](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int64](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L432)


<a id="method-capi_0a8987391e21c175"></a>
## `cbor_value_get_int64_checked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int64_checked ( const CborValue * value , int64_t * result )
```

Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

Unlike `cbor_value_get_int64`(), this function performs a check to see if the
stored integer fits in `result` without data loss. If the number is outside
the valid range for the data type, this function returns the recoverable
error CborErrorDataTooLarge. In that case, use either
cbor_value_get_uint64() (if the number is positive) or
cbor_value_get_raw_integer().

**Native result:** `CborError`.

sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

**Call shape [`cbor_value_get_int64_checked`](../document.lm2#L15819):**

```lm2
document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-803)

Source: [cborparser.c:788](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L788) · [cbor.h:450](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int64_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L450)


<a id="method-capi_15184935148ab459"></a>
## `cbor_value_get_int_checked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@int` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_get_int_checked ( const CborValue * value , int * result )
```

Retrieves the CBOR integer value that `value` points to and stores it in \a result. If the iterator `value` does not point to an integer value, the behavior is undefined, so checking with `cbor_value_get_type` or with cbor_value_is_integer is recommended.

Unlike `cbor_value_get_int`(), this function performs a check to see if the
stored integer fits in `result` without data loss. If the number is outside
the valid range for the data type, this function returns the recoverable
error CborErrorDataTooLarge. In that case, use one of the other integer
functions to obtain the value.

**Native result:** `CborError`.

sa: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64(),
cbor_value_get_uint64(), cbor_value_get_int64_checked(), cbor_value_get_raw_integer()

**Call shape [`cbor_value_get_int_checked`](../document.lm2#L15798):**

```lm2
document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-843)

Source: [cborparser.c:828](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L828) · [cbor.h:451](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_int_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L451)


<a id="method-capi_8136ee58bd80c5ba"></a>
## `cbor_value_get_map_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the number of key/value pairs in the CBOR map. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_map_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_map_length`](../document.lm2#L15901):**

```lm2
document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-583)

Source: [cbor.h:583](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_map_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L583)


<a id="method-capi_50ebc140b4cc9e85"></a>
## `cbor_value_get_next_byte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `const_uint8_t_ptr`.

```c
CBOR_INLINE_API const uint8_t * cbor_value_get_next_byte ( const CborValue * it )
```

**Native result:** `const uint8_t *`.

**Call shape [`cbor_value_get_next_byte`](../document.lm2#L16079):**

```lm2
document\binary\tinycbor\cbor_value_get_next_byte(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-362)

Source: [cbor.h:362](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_next_byte](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L362)


<a id="method-capi_70abbdab3e416886"></a>
## `cbor_value_get_raw_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@uint64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_raw_integer ( const CborValue * value , uint64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_raw_integer`](../document.lm2#L15919):**

```lm2
document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-418)

Source: [cbor.h:418](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_raw_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L418)


<a id="method-capi_b5abf7e95ffd8633"></a>
## `cbor_value_get_simple_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@uint8_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_simple_type ( const CborValue * value , uint8_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_simple_type`](../document.lm2#L15937):**

```lm2
document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-403)

Source: [cbor.h:403](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_simple_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L403)


<a id="method-capi_2346d1c8bc5f4324"></a>
## `cbor_value_get_string_chunk_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `len` | `@size_t` | Receives the decoded string or current string-chunk length in bytes. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_chunk_size ( const CborValue * value , size_t * len )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_string_chunk_size`](../document.lm2#L15875):**

```lm2
document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-520)

Source: [cbor.h:520](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_string_chunk_size](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L520)


<a id="method-capi_c2df0e994bc29db2"></a>
## `cbor_value_get_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `length` | `@size_t` | Receives the decoded string or current string-chunk length in bytes. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_string_length ( const CborValue * value , size_t * length )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_string_length`](../document.lm2#L15907):**

```lm2
document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-473)

Source: [cbor.h:473](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_string_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L473)


<a id="method-capi_475fe9fe7f66dbfe"></a>
## `cbor_value_get_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@CborTag` | Receives the current CBOR semantic tag number. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_tag ( const CborValue * value , CborTag * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_tag`](../document.lm2#L15712):**

```lm2
document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-459)

Source: [cbor.h:459](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L459)


<a id="method-capi_7bd60831b10373ad"></a>
## `cbor_value_get_text_string_chunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `bufferptr` | `const_char_ptr_ptr` | Receives the address of the current decoded string chunk within the encoded input. † |
| `len` | `@size_t` | Receives the size of the current string chunk in bytes. † |
| `next` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_text_string_chunk ( const CborValue * value , const char * * bufferptr , size_t * len , CborValue * next )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_text_string_chunk`](../document.lm2#L15639):**

```lm2
document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-549)

Source: [cbor.h:549](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_text_string_chunk](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L549)


<a id="method-capi_e5c03f8959c5fb01"></a>
## `cbor_value_get_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborType`.

```c
CBOR_INLINE_API CborType cbor_value_get_type ( const CborValue * value )
```

**Native result:** `CborType`.

**Call shape [`cbor_value_get_type`](../document.lm2#L16102):**

```lm2
document\binary\tinycbor\cbor_value_get_type(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-381)

Source: [cbor.h:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L381)


<a id="method-capi_466b0b88fb304026"></a>
## `cbor_value_get_uint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `result` | `@uint64_t` | Storage for the result produced by the operation. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_get_uint64 ( const CborValue * value , uint64_t * result )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_get_uint64`](../document.lm2#L15925):**

```lm2
document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-425)

Source: [cbor.h:425](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_get_uint64](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L425)


<a id="method-capi_8f3aa4c4a6a23c81"></a>
## `cbor_value_is_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_array ( const CborValue * value )
```

Maps and arrays

**Native result:** `bool`.

**Call shape [`cbor_value_is_array`](../document.lm2#L16112):**

```lm2
document\binary\tinycbor\cbor_value_is_array(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565)

Source: [cbor.h:564](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L564) · [cbor.h:565](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_array](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)


<a id="method-capi_2ac31514c16c4bb6"></a>
## `cbor_value_is_boolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_boolean ( const CborValue * value )
```

Booleans

**Native result:** `bool`.

**Call shape [`cbor_value_is_boolean`](../document.lm2#L16118):**

```lm2
document\binary\tinycbor\cbor_value_is_boolean(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391)

Source: [cbor.h:390](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L390) · [cbor.h:391](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)


<a id="method-capi_a67b2cea9c83f642"></a>
## `cbor_value_is_byte_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_byte_string ( const CborValue * value )
```

Strings

**Native result:** `bool`.

**Call shape [`cbor_value_is_byte_string`](../document.lm2#L16124):**

```lm2
document\binary\tinycbor\cbor_value_is_byte_string(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468)

Source: [cbor.h:467](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L467) · [cbor.h:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)


<a id="method-capi_3aa2c0b16a842617"></a>
## `cbor_value_is_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_container ( const CborValue * it )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_container`](../document.lm2#L16093):**

```lm2
document\binary\tinycbor\cbor_value_is_container(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367)

Source: [cbor.h:367](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)


<a id="method-capi_32d87554f8cac0c0"></a>
## `cbor_value_is_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_double ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_double`](../document.lm2#L16129):**

```lm2
document\binary\tinycbor\cbor_value_is_double(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624)

Source: [cbor.h:624](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)


<a id="method-capi_f2ffd961da556af2"></a>
## `cbor_value_is_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_float ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_float`](../document.lm2#L16134):**

```lm2
document\binary\tinycbor\cbor_value_is_float(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612)

Source: [cbor.h:612](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)


<a id="method-capi_0f41aa2e09f7fe52"></a>
## `cbor_value_is_half_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_half_float ( const CborValue * value )
```

Floating point

**Native result:** `bool`.

**Call shape [`cbor_value_is_half_float`](../document.lm2#L16140):**

```lm2
document\binary\tinycbor\cbor_value_is_half_float(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599)

Source: [cbor.h:598](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L598) · [cbor.h:599](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)


<a id="method-capi_774c9801f967b7b7"></a>
## `cbor_value_is_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_integer ( const CborValue * value )
```

Integers

**Native result:** `bool`.

**Call shape [`cbor_value_is_integer`](../document.lm2#L16146):**

```lm2
document\binary\tinycbor\cbor_value_is_integer(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411)

Source: [cbor.h:410](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L410) · [cbor.h:411](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)


<a id="method-capi_c1957140e474c03a"></a>
## `cbor_value_is_length_known`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_length_known ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_length_known`](../document.lm2#L16151):**

```lm2
document\binary\tinycbor\cbor_value_is_length_known(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453)

Source: [cbor.h:453](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_length_known](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)


<a id="method-capi_abfe3251c653b054"></a>
## `cbor_value_is_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_map ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_map`](../document.lm2#L16156):**

```lm2
document\binary\tinycbor\cbor_value_is_map(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567)

Source: [cbor.h:567](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_map](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)


<a id="method-capi_21099cffbce46150"></a>
## `cbor_value_is_negative_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_negative_integer ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_negative_integer`](../document.lm2#L16161):**

```lm2
document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415)

Source: [cbor.h:415](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_negative_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)


<a id="method-capi_af63011461e99dd4"></a>
## `cbor_value_is_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_null ( const CborValue * value )
```

Null & undefined type

**Native result:** `bool`.

**Call shape [`cbor_value_is_null`](../document.lm2#L16167):**

```lm2
document\binary\tinycbor\cbor_value_is_null(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385)

Source: [cbor.h:384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L384) · [cbor.h:385](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_null](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)


<a id="method-capi_ebcbf7e0173784de"></a>
## `cbor_value_is_simple_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_simple_type ( const CborValue * value )
```

Simple types

**Native result:** `bool`.

**Call shape [`cbor_value_is_simple_type`](../document.lm2#L16173):**

```lm2
document\binary\tinycbor\cbor_value_is_simple_type(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401)

Source: [cbor.h:400](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L400) · [cbor.h:401](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_simple_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)


<a id="method-capi_71b4abcc695ccfdd"></a>
## `cbor_value_is_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_tag ( const CborValue * value )
```

Tags

**Native result:** `bool`.

**Call shape [`cbor_value_is_tag`](../document.lm2#L16179):**

```lm2
document\binary\tinycbor\cbor_value_is_tag(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457)

Source: [cbor.h:456](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L456) · [cbor.h:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)


<a id="method-capi_ca664bb3647a78a4"></a>
## `cbor_value_is_text_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_text_string ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_text_string`](../document.lm2#L16184):**

```lm2
document\binary\tinycbor\cbor_value_is_text_string(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470)

Source: [cbor.h:470](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)


<a id="method-capi_c9809536c609ebe4"></a>
## `cbor_value_is_undefined`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_undefined ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_undefined`](../document.lm2#L16189):**

```lm2
document\binary\tinycbor\cbor_value_is_undefined(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387)

Source: [cbor.h:387](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_undefined](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)


<a id="method-capi_a152960d8960cc9f"></a>
## `cbor_value_is_unsigned_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_unsigned_integer ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_unsigned_integer`](../document.lm2#L16194):**

```lm2
document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413)

Source: [cbor.h:413](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_unsigned_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)


<a id="method-capi_e5d715e8e5b394f8"></a>
## `cbor_value_is_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_is_valid ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_is_valid`](../document.lm2#L16199):**

```lm2
document\binary\tinycbor\cbor_value_is_valid(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379)

Source: [cbor.h:379](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_valid](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)


<a id="method-capi_76f4677539275bad"></a>
## `cbor_value_leave_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `recursed` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_leave_container ( CborValue * it , const CborValue * recursed )
```

Updates `it` to point to the next element after the container. The \a recursed object needs to point to the element obtained either by advancing the last element of the container (via cbor_value_advance(), cbor_value_advance_fixed(), a nested cbor_value_leave_container(), or the \c next pointer from cbor_value_copy_string() or cbor_value_dup_string()).

The `it` and `recursed` parameters must be the exact same as passed to
cbor_value_enter_container().

**Native result:** `CborError`.

sa: cbor_value_enter_container(), cbor_value_at_end()

**Call shape [`cbor_value_leave_container`](../document.lm2#L15570):**

```lm2
document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-618)

Source: [cborparser.c:606](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L606) · [cbor.h:370](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_leave_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)


<a id="method-capi_1d91494299aeb24a"></a>
## `cbor_value_map_find_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `map` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `string` | `const_char_ptr` | Character data processed by this text operation. † |
| `element` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_map_find_value ( const CborValue * map , const char * string , CborValue * element )
```

Attempts to find the value in map `map` that corresponds to the text string entry `string.` If the iterator `value` does not point to a CBOR map, the behaviour is undefined, so checking with `cbor_value_get_type` or \ref cbor_value_is_map is recommended.

If the item is found, it is stored in `element.` If no item is found
matching the key, then `element` will contain an element of type \ref
CborInvalidType. Matching is performed using
cbor_value_text_string_equals(), so tagged strings will also match.

This function has a time complexity of O(n) where n is the number of
elements in the map to be searched. In addition, this function is has O(n)
memory requirement based on the number of nested containers (maps or arrays)
found as elements of this map.

**Native result:** `CborError`.

sa: cbor_value_is_valid(), cbor_value_text_string_equals(), cbor_value_advance()

**Call shape [`cbor_value_map_find_value`](../document.lm2#L15656):**

```lm2
document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1402)

Source: [cborparser.c:1384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1384) · [cbor.h:596](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_map_find_value](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)


<a id="method-capi_fe7dea9d4c6a1870"></a>
## `cbor_value_reparse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_reparse ( CborValue * it )
```

const uint8_t *cbor_value_get_next_byte(const CborValue *it)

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

**Native result:** `CborError`.

sa: cbor_value_at_end()

**Call shape [`cbor_value_reparse`](../document.lm2#L16026):**

```lm2
document\binary\tinycbor\cbor_value_reparse(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-397)

Source: [cborparser.c:372](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L372) · [cbor.h:364](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_reparse](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)


<a id="method-capi_87b6c7149ae690cc"></a>
## `cbor_value_skip_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_skip_tag ( CborValue * it )
```

Advances the CBOR value `it` until it no longer points to a tag. If `it` is already not pointing to a tag, then this function returns it unchanged.

This function does not run in constant time: it will run on O(n) for n being
the number of tags. It does use constant memory (O(1) memory requirements).

**Native result:** `CborError`.

sa: cbor_value_advance_fixed(), cbor_value_advance()

**Call shape [`cbor_value_skip_tag`](../document.lm2#L16033):**

```lm2
document\binary\tinycbor\cbor_value_skip_tag(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-542)

Source: [cborparser.c:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L533) · [cbor.h:465](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_skip_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)


<a id="method-capi_015f229ff25f7b26"></a>
## `cbor_value_string_iteration_at_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `native_bool`.

```c
CBOR_INLINE_API bool cbor_value_string_iteration_at_end ( const CborValue * value )
```

**Native result:** `bool`.

**Call shape [`cbor_value_string_iteration_at_end`](../document.lm2#L16204):**

```lm2
document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526)

Source: [cbor.h:526](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_string_iteration_at_end](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)


<a id="method-capi_71903a288229a3c0"></a>
## `cbor_value_text_string_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `string` | `const_char_ptr` | Character data processed by this text operation. † |
| `result` | `@native_bool` | Receives whether the decoded text string equals the comparison string. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_text_string_equals ( const CborValue * value , const char * string , bool * result )
```

Compares the entry `value` with the string `string` and stores the result in `result.` If the value is different from `string` `result` will contain `false.`

The entry at `value` may be a tagged string. If `value` is not a string or
a tagged string, the comparison result will be false.

CBOR requires text strings to be encoded in UTF-8, but this function does
not validate either the strings in the stream or the string `string` to be
matched. Moreover, comparison is done on strict codepoint comparison,
without any Unicode normalization.

This function may not run in constant time (it will run in O(n) time on the
number of chunks). It requires constant memory (O(1)).

**Native result:** `CborError`.

sa: cbor_value_skip_tag(), cbor_value_copy_text_string()

**Call shape [`cbor_value_text_string_equals`](../document.lm2#L15672):**

```lm2
document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1314)

Source: [cborparser.c:1296](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1296) · [cbor.h:562](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562) · [cborparser.c:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborparser.c#L1296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_text_string_equals](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562)


<a id="method-capi_49b1d2618442d29d"></a>
## `cbor_value_to_pretty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@FILE` | C file stream used by the operation. † |
| `value` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_INLINE_API CborError cbor_value_to_pretty ( FILE * out , const CborValue * value )
```

**Native result:** `CborError`.

**Call shape [`cbor_value_to_pretty`](../document.lm2#L15611):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cbor.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712)

Source: [cbor.h:712](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)


<a id="method-capi_e28bd8f6a1c33db7"></a>
## `cbor_value_to_pretty_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@FILE` | C file stream used by the operation. † |
| `value` | `@CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_to_pretty_advance ( FILE * out , CborValue * value )
```

Converts the current CBOR type pointed to by `value` to its textual representation and writes it to the `out` stream. If an error occurs, this function returns an error code similar to CborParsing.

If no error ocurred, this function advances `value` to the next element.
Often, concatenating the text representation of multiple elements can be
done by appending a comma to the output stream in between calls to this
function.

**Native result:** `CborError`.

sa: cbor_value_to_pretty(), cbor_value_to_pretty_stream(), cbor_value_to_json_advance()

**Call shape [`cbor_value_to_pretty_advance`](../document.lm2#L15584):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborpretty_stdio.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-63)

Source: [cborpretty_stdio.c:51](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L51) · [cbor.h:711](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty_advance](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)


<a id="method-capi_4a8e7fb84e3628b4"></a>
## `cbor_value_to_pretty_advance_flags`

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

The following API requires a hosted C implementation (uses FILE*)

Converts the current CBOR type pointed to by `value` to its textual
representation and writes it to the `out` stream. If an error occurs, this
function returns an error code similar to CborParsing.

The textual representation can be controlled by the `flags` parameter (see
CborPrettyFlags for more information).

If no error ocurred, this function advances `value` to the next element.
Often, concatenating the text representation of multiple elements can be
done by appending a comma to the output stream in between calls to this
function.

**Native result:** `CborError`.

sa: cbor_value_to_pretty_stream(), cbor_value_to_pretty(), cbor_value_to_json_advance()

**Call shape [`cbor_value_to_pretty_advance_flags`](../document.lm2#L15599):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborpretty_stdio.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-83)

Source: [cborpretty_stdio.c:68](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L68) · [cbor.h:708](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L708) · [cbor.h:710](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L710) · [cborpretty_stdio.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborpretty_stdio.c#L68) · [cbor.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty_advance_flags](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L710)


<a id="method-capi_2074081b3bf81f81"></a>
## `cbor_value_to_pretty_stream`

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

Converts the current CBOR type pointed by `value` to its textual representation and writes it to the stream by calling the `streamFunction.` If an error occurs, this function returns an error code similar to CborParsing.

The textual representation can be controlled by the `flags` parameter (see
CborPrettyFlags for more information).

If no error ocurred, this function advances `value` to the next element.
Often, concatenating the text representation of multiple elements can be
done by appending a comma to the output stream in between calls to this
function.

The `streamFunction` function will be called with the `token` value as the
first parameter and a printf-style format string as the second, with a variable
number of further parameters.

**Native result:** `CborError`.

sa: cbor_value_to_pretty(), cbor_value_to_json_advance()

**Call shape [`cbor_value_to_pretty_stream`](../document.lm2#L15251):**

```lm2
document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborpretty.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-578)

Source: [cborpretty.c:558](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty.c#L558) · [cbor.h:706](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706) · [cborpretty.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborpretty.c#L558)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty_stream](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706)


<a id="method-capi_d1d1b3736292a29c"></a>
## `cbor_value_validate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |
| `flags` | `uint32_t` | CBOR validation checks and restrictions to apply to the encoded item. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_validate ( const CborValue * it , uint32_t flags )
```

Performs a full validation, controlled by the `flags` options, of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no errors will appear during parsing.

If `flags` is CborValidateBasic, the result should be the same as
cbor_value_validate_basic().

This function has the same timing and memory requirements as
cbor_value_advance() and cbor_value_validate_basic().

**Native result:** `CborError`.

sa: CborValidationFlags, cbor_value_validate_basic(), cbor_value_advance()

**Call shape [`cbor_value_validate`](../document.lm2#L15968):**

```lm2
document\binary\tinycbor\cbor_value_validate(input_it input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborvalidation.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-640)

Source: [cborvalidation.c:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborvalidation.c#L626) · [cbor.h:680](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680) · [cborvalidation.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborvalidation.c#L626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_validate](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680)


<a id="method-capi_f6842a0b06e031f2"></a>
## `cbor_value_validate_basic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `it` | `@const_CborValue` | Iterator positioned at a value in the encoded CBOR input. † |

**LMX result type:** `CborError`.

```c
CBOR_API CborError cbor_value_validate_basic ( const CborValue * it )
```

Performs a basic validation of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no other errors will appear during parsing.

A basic validation checks for:
- absence of undefined additional information bytes;
- well-formedness of all numbers, lengths, and simple values;
- string contents match reported sizes;
- arrays and maps contain the number of elements they are reported to have;

For further checks, see cbor_value_validate().

This function has the same timing and memory requirements as
cbor_value_advance().

**Native result:** `CborError`.

sa: cbor_value_validate(), cbor_value_advance()

**Call shape [`cbor_value_validate_basic`](../document.lm2#L16070):**

```lm2
document\binary\tinycbor\cbor_value_validate_basic(input_it)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cborparser.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-433)

Source: [cborparser.c:414](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L414) · [cbor.h:358](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_validate_basic](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)
