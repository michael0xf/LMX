# archives:cmp — method reference

Pinned source version: `v20`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_3fede6602bf80f33"></a>
## `cmp_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `buf` | `@` | Application I/O state stored in ctx.buf for the supplied reader, skipper and writer callbacks. † |
| `read` | `cmp_reader` | Callback that reads the requested number of bytes through the CMP context. † |
| `skip` | `cmp_skipper` | Callback that skips the requested number of input bytes. † |
| `write` | `cmp_writer` | Callback that writes the supplied bytes through the CMP context. † |

```c
void cmp_init ( cmp_ctx_t * ctx , void * buf , cmp_reader read , cmp_skipper skip , cmp_writer write )
```

Initializes a CMP context

If you don't intend to read, `read` may be NULL, but calling `*read*`
functions will crash; there is no check.

`skip` may be NULL, in which case skipping functions will use `read`.

If you don't intend to write, `write` may be NULL, but calling `*write*`
functions will crash; there is no check.

**Native result:** `void`.

**Call shape [`cmp_init`](../document.lm2#L1139):**

```lm2
document\binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-789)

Source: [cmp.h:126](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L126) · [cmp.h:137](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L137)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_init](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L137)


<a id="method-capi_08f8746b69de6589"></a>
## `cmp_mp_version`

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
uint32_t cmp_mp_version ( void )
```

Returns the MessagePack version employed by CMP

**Native result:** `uint32_t`.

**Call shape [`cmp_mp_version`](../document.lm2#L2157):**

```lm2
document\binary\cmp\cmp_mp_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cmp.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-803)

Source: [cmp.h:144](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L144) · [cmp.h:145](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_mp_version](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L145)


<a id="method-capi_a349d6df85ff3434"></a>
## `cmp_object_as_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the element count declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_array ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_array`](../document.lm2#L2099):**

```lm2
document\binary\cmp\cmp_object_as_array(input_obj input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3467)

Source: [cmp.h:546](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)


<a id="method-capi_3f4e9f8a777e8c8f"></a>
## `cmp_object_as_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_bin ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_bin`](../document.lm2#L2105):**

```lm2
document\binary\cmp\cmp_object_as_bin(input_obj input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3455)

Source: [cmp.h:545](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)


<a id="method-capi_20e4b5ec0be71f3b"></a>
## `cmp_object_as_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `b` | `@native_bool` | Destination receiving the decoded MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_bool ( const cmp_object_t * obj , bool * b )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_bool`](../document.lm2#L2064):**

```lm2
document\binary\cmp\cmp_object_as_bool(input_obj input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3429)

Source: [cmp.h:543](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)


<a id="method-capi_b55fc75e15ec4e10"></a>
## `cmp_object_as_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_char ( const cmp_object_t * obj , int8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_char`](../document.lm2#L2038):**

```lm2
document\binary\cmp\cmp_object_as_char(input_obj input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3223)

Source: [cmp.h:531](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)


<a id="method-capi_f663c09d77551222"></a>
## `cmp_object_as_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `d` | `@double` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_double ( const cmp_object_t * obj , double * d )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_double`](../document.lm2#L1972):**

```lm2
document\binary\cmp\cmp_object_as_double(input_obj input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3419)

Source: [cmp.h:542](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)


<a id="method-capi_099616cade140962"></a>
## `cmp_object_as_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_ext ( const cmp_object_t * obj , int8_t * type , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_ext`](../document.lm2#L2052):**

```lm2
document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3491)

Source: [cmp.h:548](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)


<a id="method-capi_6b360e7e2776082f"></a>
## `cmp_object_as_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `f` | `@float` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_float ( const cmp_object_t * obj , float * f )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_float`](../document.lm2#L1984):**

```lm2
document\binary\cmp\cmp_object_as_float(input_obj input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3410)

Source: [cmp.h:541](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)


<a id="method-capi_d80f076aa2057ba9"></a>
## `cmp_object_as_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `i` | `@int32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_int ( const cmp_object_t * obj , int32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_int`](../document.lm2#L2008):**

```lm2
document\binary\cmp\cmp_object_as_int(input_obj input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3269)

Source: [cmp.h:533](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)


<a id="method-capi_0fc31368ad0faa54"></a>
## `cmp_object_as_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_long ( const cmp_object_t * obj , int64_t * d )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_long`](../document.lm2#L2020):**

```lm2
document\binary\cmp\cmp_object_as_long(input_obj input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3301)

Source: [cmp.h:534](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)


<a id="method-capi_1b573a2e8fa7660f"></a>
## `cmp_object_as_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_map ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_map`](../document.lm2#L2111):**

```lm2
document\binary\cmp\cmp_object_as_map(input_obj input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3479)

Source: [cmp.h:547](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)


<a id="method-capi_d654b1afb8f02b91"></a>
## `cmp_object_as_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `s` | `@int16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_short ( const cmp_object_t * obj , int16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_short`](../document.lm2#L1996):**

```lm2
document\binary\cmp\cmp_object_as_short(input_obj input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3243)

Source: [cmp.h:532](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)


<a id="method-capi_442eb744dfa1c7d2"></a>
## `cmp_object_as_sinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_sinteger ( const cmp_object_t * obj , int64_t * d )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_sinteger`](../document.lm2#L2026):**

```lm2
document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3339)

Source: [cmp.h:535](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_sinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)


<a id="method-capi_fa39518565586329"></a>
## `cmp_object_as_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_str ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_str`](../document.lm2#L2117):**

```lm2
document\binary\cmp\cmp_object_as_str(input_obj input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3442)

Source: [cmp.h:544](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)


<a id="method-capi_3007fc834a02c3ff"></a>
## `cmp_object_as_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_uchar ( const cmp_object_t * obj , uint8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_uchar`](../document.lm2#L2147):**

```lm2
document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3343)

Source: [cmp.h:536](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)


<a id="method-capi_883053314cf11aa8"></a>
## `cmp_object_as_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `i` | `@uint32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_uint ( const cmp_object_t * obj , uint32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_uint`](../document.lm2#L2088):**

```lm2
document\binary\cmp\cmp_object_as_uint(input_obj input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3368)

Source: [cmp.h:538](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)


<a id="method-capi_fdcd079d931ab1d3"></a>
## `cmp_object_as_uinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_uinteger ( const cmp_object_t * obj , uint64_t * u )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_uinteger`](../document.lm2#L2129):**

```lm2
document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3405)

Source: [cmp.h:540](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)


<a id="method-capi_6d6babbc95cdf40b"></a>
## `cmp_object_as_ulong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_ulong ( const cmp_object_t * obj , uint64_t * u )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_ulong`](../document.lm2#L2135):**

```lm2
document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3385)

Source: [cmp.h:539](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)


<a id="method-capi_6a6599d19c1ae86e"></a>
## `cmp_object_as_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `s` | `@uint16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_ushort ( const cmp_object_t * obj , uint16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_ushort`](../document.lm2#L2076):**

```lm2
document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3354)

Source: [cmp.h:537](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)


<a id="method-capi_91b77528e98c2eed"></a>
## `cmp_object_is_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_array ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_array`](../document.lm2#L2218):**

```lm2
document\binary\cmp\cmp_object_is_array(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3185)

Source: [cmp.h:527](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)


<a id="method-capi_f72b4aa6c9a1cfce"></a>
## `cmp_object_is_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_bin ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_bin`](../document.lm2#L2223):**

```lm2
document\binary\cmp\cmp_object_is_bin(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3174)

Source: [cmp.h:526](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)


<a id="method-capi_00fbcc382aa185d3"></a>
## `cmp_object_is_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_bool ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_bool`](../document.lm2#L2228):**

```lm2
document\binary\cmp\cmp_object_is_bool(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3155)

Source: [cmp.h:524](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)


<a id="method-capi_ad8d08967e7cc141"></a>
## `cmp_object_is_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_char ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_char`](../document.lm2#L2233):**

```lm2
document\binary\cmp\cmp_object_is_char(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3033)

Source: [cmp.h:511](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)


<a id="method-capi_56eefb40807336ef"></a>
## `cmp_object_is_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_double ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_double`](../document.lm2#L2238):**

```lm2
document\binary\cmp\cmp_object_is_double(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3141)

Source: [cmp.h:522](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)


<a id="method-capi_01aefe347850432f"></a>
## `cmp_object_is_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_ext ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_ext`](../document.lm2#L2243):**

```lm2
document\binary\cmp\cmp_object_is_ext(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3207)

Source: [cmp.h:529](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)


<a id="method-capi_92faedb4bd201a55"></a>
## `cmp_object_is_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_float ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_float`](../document.lm2#L2248):**

```lm2
document\binary\cmp\cmp_object_is_float(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3134)

Source: [cmp.h:521](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)


<a id="method-capi_17b1de9630b7c7c5"></a>
## `cmp_object_is_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_int ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_int`](../document.lm2#L2253):**

```lm2
document\binary\cmp\cmp_object_is_int(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3054)

Source: [cmp.h:513](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)


<a id="method-capi_46221a274e9be8e1"></a>
## `cmp_object_is_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Pointer to an initialized cmp_object_t whose type tag is inspected. The object is not changed. |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_long ( const cmp_object_t * obj )
```

Inspect the type tag of an already decoded MessagePack object. The predicate accepts the signed integer encodings NEGATIVE_FIXNUM, SINT8, SINT16, SINT32 and SINT64. It does not read bytes from a stream or convert the stored value.

**Result:** true for the five signed integer encodings listed above; false for every other type tag, including unsigned encodings.

**C usage example:**

```c
cmp_object_t object = {0};
object.type = CMP_TYPE_SINT32;
object.as.s32 = 42;
bool is_signed = cmp_object_is_long(&object); /* true */
```

Written usage example based on the pinned implementation and public object layout. All read fields are initialized. It has not been executed as part of the LMX adapter checks.

**Call shape [`cmp_object_is_long`](../document.lm2#L2264):**

```lm2
document\binary\cmp\cmp_object_is_long(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3066)

Source: [cmp.c:3066](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.c#L3066) · [cmp.h:514](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)


<a id="method-capi_21d879cc75dcaa27"></a>
## `cmp_object_is_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_map ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_map`](../document.lm2#L2269):**

```lm2
document\binary\cmp\cmp_object_is_map(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3196)

Source: [cmp.h:528](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)


<a id="method-capi_6a53fb22002fd686"></a>
## `cmp_object_is_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_nil ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_nil`](../document.lm2#L2274):**

```lm2
document\binary\cmp\cmp_object_is_nil(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3148)

Source: [cmp.h:523](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)


<a id="method-capi_b1f5869b26b1c635"></a>
## `cmp_object_is_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_short ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_short`](../document.lm2#L2279):**

```lm2
document\binary\cmp\cmp_object_is_short(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3043)

Source: [cmp.h:512](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)


<a id="method-capi_41246de74ca34323"></a>
## `cmp_object_is_sinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_sinteger ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_sinteger`](../document.lm2#L2284):**

```lm2
document\binary\cmp\cmp_object_is_sinteger(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3079)

Source: [cmp.h:515](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_sinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)


<a id="method-capi_1ac5dff37f26a81e"></a>
## `cmp_object_is_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_str ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_str`](../document.lm2#L2289):**

```lm2
document\binary\cmp\cmp_object_is_str(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3162)

Source: [cmp.h:525](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)


<a id="method-capi_7bba487c44e95017"></a>
## `cmp_object_is_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_uchar ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_uchar`](../document.lm2#L2294):**

```lm2
document\binary\cmp\cmp_object_is_uchar(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3083)

Source: [cmp.h:516](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)


<a id="method-capi_b0b69161659ae720"></a>
## `cmp_object_is_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_uint ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_uint`](../document.lm2#L2299):**

```lm2
document\binary\cmp\cmp_object_is_uint(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3105)

Source: [cmp.h:518](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)


<a id="method-capi_a63029ee591e75fe"></a>
## `cmp_object_is_uinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_uinteger ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_uinteger`](../document.lm2#L2304):**

```lm2
document\binary\cmp\cmp_object_is_uinteger(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3130)

Source: [cmp.h:520](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)


<a id="method-capi_ff0157105cb8d1d3"></a>
## `cmp_object_is_ulong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_ulong ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_ulong`](../document.lm2#L2309):**

```lm2
document\binary\cmp\cmp_object_is_ulong(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3117)

Source: [cmp.h:519](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)


<a id="method-capi_d1e4a15e0b84f446"></a>
## `cmp_object_is_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_ushort ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_ushort`](../document.lm2#L2314):**

```lm2
document\binary\cmp\cmp_object_is_ushort(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3093)

Source: [cmp.h:517](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)


<a id="method-capi_e546ee344773b4e7"></a>
## `cmp_object_to_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |
| `buf_size` | `uint32_t` | Capacity of data in bytes; string conversion requires room for a final zero byte. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_to_bin ( cmp_ctx_t * ctx , const cmp_object_t * obj , void * data , uint32_t buf_size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_to_bin`](../document.lm2#L1253):**

```lm2
document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3536)

Source: [cmp.h:551](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_to_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)


<a id="method-capi_052002edec359ef7"></a>
## `cmp_object_to_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `data` | `@char` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |
| `buf_size` | `uint32_t` | Capacity of data in bytes; string conversion requires room for a final zero byte. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_to_str ( cmp_ctx_t * ctx , const cmp_object_t * obj , char * data , uint32_t buf_size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_to_str`](../document.lm2#L1269):**

```lm2
document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3509)

Source: [cmp.h:550](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_to_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)


<a id="method-capi_22f8817c61e3d3ba"></a>
## `cmp_read_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the element count declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_array ( cmp_ctx_t * ctx , uint32_t * size )
```

Reads an array from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_array`](../document.lm2#L1647):**

```lm2
document\binary\cmp\cmp_read_array(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2416)

Source: [cmp.h:311](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L311) · [cmp.h:312](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L312)


<a id="method-capi_7220f2a38690864d"></a>
## `cmp_read_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |
| `size` | `@uint32_t` | On entry, capacity of data in bytes; after a successful read, the payload length. A string additionally needs room for its terminating zero. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bin ( cmp_ctx_t * ctx , void * data , uint32_t * size )
```

Reads packed binary data from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_bin`](../document.lm2#L1154):**

```lm2
document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2396)

Source: [cmp.h:308](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L308) · [cmp.h:309](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L309)


<a id="method-capi_84ad69c964891e61"></a>
## `cmp_read_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bin_size ( cmp_ctx_t * ctx , uint32_t * size )
```

Reads the size of packed binary data from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_bin_size`](../document.lm2#L1654):**

```lm2
document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2378)

Source: [cmp.h:305](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L305) · [cmp.h:306](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bin_size](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L306)


<a id="method-capi_84d40b2abdd0f6e5"></a>
## `cmp_read_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `@native_bool` | Destination receiving the decoded MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bool ( cmp_ctx_t * ctx , bool * b )
```

Reads a boolean from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_bool`](../document.lm2#L1597):**

```lm2
document\binary\cmp\cmp_read_bool(input_ctx input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2298)

Source: [cmp.h:287](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L287) · [cmp.h:288](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L288)


<a id="method-capi_83de7996539440de"></a>
## `cmp_read_bool_as_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `@uint8_t` | Destination receiving the decoded MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bool_as_u8 ( cmp_ctx_t * ctx , uint8_t * b )
```

Reads a boolean as an unsigned char from the backend; this is useful if your application uses a different boolean type.

**Native result:** `bool`.

**Call shape [`cmp_read_bool_as_u8`](../document.lm2#L1713):**

```lm2
document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2317)

Source: [cmp.h:290](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L290) · [cmp.h:294](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_bool_as_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L294)


<a id="method-capi_10dc3be6cc15a17a"></a>
## `cmp_read_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_char ( cmp_ctx_t * ctx , int8_t * c )
```

Reads a signed integer that fits inside a signed char

**Native result:** `bool`.

**Call shape [`cmp_read_char`](../document.lm2#L1382):**

```lm2
document\binary\cmp\cmp_read_char(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1862)

Source: [cmp.h:246](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L246) · [cmp.h:247](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L247)


<a id="method-capi_cd203e526f8457d0"></a>
## `cmp_read_decimal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@double` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_decimal ( cmp_ctx_t * ctx , double * d )
```

Reads a floating point value (either single or double-precision) from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_decimal`](../document.lm2#L1282):**

```lm2
document\binary\cmp\cmp_read_decimal(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2265)

Source: [cmp.h:276](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L276) · [cmp.h:281](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_decimal](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L281)


<a id="method-capi_3d74fceccddab0d3"></a>
## `cmp_read_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@double` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_double ( cmp_ctx_t * ctx , double * d )
```

**Native result:** `bool`.

**Call shape [`cmp_read_double`](../document.lm2#L1288):**

```lm2
document\binary\cmp\cmp_read_double(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2249)

Source: [cmp.h:484](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L484)


<a id="method-capi_8a0537806914a32c"></a>
## `cmp_read_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint32_t` | Destination receiving the extension payload length in bytes; data must have sufficient storage for that payload. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size , void * data )
```

Reads an extended type from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_ext`](../document.lm2#L1546):**

```lm2
document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2690)

Source: [cmp.h:320](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L320) · [cmp.h:321](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L321)


<a id="method-capi_2bb7e4a7d205b27a"></a>
## `cmp_read_ext16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint16_t` | Destination receiving the extension payload length in bytes; data must have sufficient storage for that payload. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext16 ( cmp_ctx_t * ctx , int8_t * type , uint16_t * size , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ext16`](../document.lm2#L1507):**

```lm2
document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2627)

Source: [cmp.h:501](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L501)


<a id="method-capi_b59c60a9923f76a9"></a>
## `cmp_read_ext16_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint16_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext16_marker ( cmp_ctx_t * ctx , int8_t * type , uint16_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ext16_marker`](../document.lm2#L1491):**

```lm2
document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2610)

Source: [cmp.h:500](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L500)


<a id="method-capi_129ac3d148b97f9c"></a>
## `cmp_read_ext32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint32_t` | Destination receiving the extension payload length in bytes; data must have sufficient storage for that payload. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext32 ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ext32`](../document.lm2#L1554):**

```lm2
document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2655)

Source: [cmp.h:503](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L503)


<a id="method-capi_3cee855ee91387f2"></a>
## `cmp_read_ext32_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext32_marker ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ext32_marker`](../document.lm2#L1521):**

```lm2
document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2638)

Source: [cmp.h:502](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L502)


<a id="method-capi_60f435cd58d7a79c"></a>
## `cmp_read_ext8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint8_t` | Destination receiving the extension payload length in bytes; data must have sufficient storage for that payload. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext8 ( cmp_ctx_t * ctx , int8_t * type , uint8_t * size , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ext8`](../document.lm2#L1584):**

```lm2
document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2599)

Source: [cmp.h:499](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L499)


<a id="method-capi_54b7c40f758854bd"></a>
## `cmp_read_ext8_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint8_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext8_marker ( cmp_ctx_t * ctx , int8_t * type , uint8_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ext8_marker`](../document.lm2#L1568):**

```lm2
document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2582)

Source: [cmp.h:498](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L498)


<a id="method-capi_fef7bf9cb72772a6"></a>
## `cmp_read_ext_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ext_marker ( cmp_ctx_t * ctx , int8_t * type , uint32_t * size )
```

Reads the extended type's marker from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_ext_marker`](../document.lm2#L1529):**

```lm2
document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2666)

Source: [cmp.h:317](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L317) · [cmp.h:318](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ext_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L318)


<a id="method-capi_2926223a009f50f0"></a>
## `cmp_read_fixext1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext1 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext1`](../document.lm2#L1449):**

```lm2
document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2467)

Source: [cmp.h:488](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext1](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L488)


<a id="method-capi_8f2b5e983bb08fc5"></a>
## `cmp_read_fixext16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext16 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext16`](../document.lm2#L1456):**

```lm2
document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2571)

Source: [cmp.h:496](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L496)


<a id="method-capi_a90b7bcad1e71f92"></a>
## `cmp_read_fixext16_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext16_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext16_marker`](../document.lm2#L1411):**

```lm2
document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2556)

Source: [cmp.h:495](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L495)


<a id="method-capi_d079766e66ff1e7e"></a>
## `cmp_read_fixext1_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext1_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext1_marker`](../document.lm2#L1417):**

```lm2
document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2452)

Source: [cmp.h:487](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext1_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L487)


<a id="method-capi_7ba8c85e586a504e"></a>
## `cmp_read_fixext2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext2 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext2`](../document.lm2#L1463):**

```lm2
document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2493)

Source: [cmp.h:490](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext2](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L490)


<a id="method-capi_849012147dd26c29"></a>
## `cmp_read_fixext2_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext2_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext2_marker`](../document.lm2#L1423):**

```lm2
document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2478)

Source: [cmp.h:489](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext2_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L489)


<a id="method-capi_6b913f724dc83d07"></a>
## `cmp_read_fixext4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext4 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext4`](../document.lm2#L1470):**

```lm2
document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2519)

Source: [cmp.h:492](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L492)


<a id="method-capi_2e2daa0b1e32d56f"></a>
## `cmp_read_fixext4_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext4_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext4_marker`](../document.lm2#L1429):**

```lm2
document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2504)

Source: [cmp.h:491](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext4_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L491)


<a id="method-capi_a53d847888eb325b"></a>
## `cmp_read_fixext8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext8 ( cmp_ctx_t * ctx , int8_t * type , void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext8`](../document.lm2#L1477):**

```lm2
document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2545)

Source: [cmp.h:494](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L494)


<a id="method-capi_2e4ec09e597106dd"></a>
## `cmp_read_fixext8_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_fixext8_marker ( cmp_ctx_t * ctx , int8_t * type )
```

**Native result:** `bool`.

**Call shape [`cmp_read_fixext8_marker`](../document.lm2#L1435):**

```lm2
document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2530)

Source: [cmp.h:493](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_fixext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L493)


<a id="method-capi_91e58b5bb6d7beff"></a>
## `cmp_read_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `f` | `@float` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_float ( cmp_ctx_t * ctx , float * f )
```

**Native result:** `bool`.

**Call shape [`cmp_read_float`](../document.lm2#L1300):**

```lm2
document\binary\cmp\cmp_read_float(input_ctx input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2233)

Source: [cmp.h:483](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L483)


<a id="method-capi_3514fd0c28e1008c"></a>
## `cmp_read_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `@int32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_int ( cmp_ctx_t * ctx , int32_t * i )
```

Reads a signed integer that fits inside a signed int

**Native result:** `bool`.

**Call shape [`cmp_read_int`](../document.lm2#L1332):**

```lm2
document\binary\cmp\cmp_read_int(input_ctx input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1920)

Source: [cmp.h:252](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L252) · [cmp.h:253](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L253)


<a id="method-capi_1b54c8c3fd10a8d6"></a>
## `cmp_read_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_integer ( cmp_ctx_t * ctx , int64_t * d )
```

Reads a signed integer

**Native result:** `bool`.

**Call shape [`cmp_read_integer`](../document.lm2#L1351):**

```lm2
document\binary\cmp\cmp_read_integer(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2002)

Source: [cmp.h:258](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L258) · [cmp.h:259](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_integer](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L259)


<a id="method-capi_66826444ede93677"></a>
## `cmp_read_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_long ( cmp_ctx_t * ctx , int64_t * d )
```

Reads a signed integer that fits inside a signed long

**Native result:** `bool`.

**Call shape [`cmp_read_long`](../document.lm2#L1358):**

```lm2
document\binary\cmp\cmp_read_long(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1958)

Source: [cmp.h:255](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L255) · [cmp.h:256](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L256)


<a id="method-capi_2240241f04c0eaf3"></a>
## `cmp_read_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_map ( cmp_ctx_t * ctx , uint32_t * size )
```

Reads a map from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_map`](../document.lm2#L1661):**

```lm2
document\binary\cmp\cmp_read_map(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2434)

Source: [cmp.h:314](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L314) · [cmp.h:315](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L315)


<a id="method-capi_8f813f73ae5de48f"></a>
## `cmp_read_nfix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_nfix ( cmp_ctx_t * ctx , int8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_nfix`](../document.lm2#L1388):**

```lm2
document\binary\cmp\cmp_read_nfix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1770)

Source: [cmp.h:468](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_nfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L468)


<a id="method-capi_3a911def11096667"></a>
## `cmp_read_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_nil ( cmp_ctx_t * ctx )
```

"Reads" (more like "skips") a NULL value from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_nil`](../document.lm2#L2184):**

```lm2
document\binary\cmp\cmp_read_nil(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2285)

Source: [cmp.h:284](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L284) · [cmp.h:285](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L285)


<a id="method-capi_a9b0ed096c10b257"></a>
## `cmp_read_object`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

Reads an object from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_object`](../document.lm2#L1182):**

```lm2
document\binary\cmp\cmp_read_object(input_ctx input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2701)

Source: [cmp.h:323](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L323) · [cmp.h:324](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L324)


<a id="method-capi_cec189b9f883e14b"></a>
## `cmp_read_pfix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_pfix ( cmp_ctx_t * ctx , uint8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_pfix`](../document.lm2#L1724):**

```lm2
document\binary\cmp\cmp_read_pfix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1755)

Source: [cmp.h:467](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_pfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L467)


<a id="method-capi_27a175e70d4ebdf1"></a>
## `cmp_read_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `@int16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_s16 ( cmp_ctx_t * ctx , int16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_read_s16`](../document.lm2#L1312):**

```lm2
document\binary\cmp\cmp_read_s16(input_ctx input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1817)

Source: [cmp.h:472](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L472)


<a id="method-capi_cbc8f9742152c0c4"></a>
## `cmp_read_s32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `@int32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_s32 ( cmp_ctx_t * ctx , int32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_read_s32`](../document.lm2#L1338):**

```lm2
document\binary\cmp\cmp_read_s32(input_ctx input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1832)

Source: [cmp.h:473](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L473)


<a id="method-capi_0d3ffc3d55f93dea"></a>
## `cmp_read_s64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `l` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_s64 ( cmp_ctx_t * ctx , int64_t * l )
```

**Native result:** `bool`.

**Call shape [`cmp_read_s64`](../document.lm2#L1369):**

```lm2
document\binary\cmp\cmp_read_s64(input_ctx input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1847)

Source: [cmp.h:474](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L474)


<a id="method-capi_0b04e0e93a8b6347"></a>
## `cmp_read_s8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_s8 ( cmp_ctx_t * ctx , int8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_s8`](../document.lm2#L1394):**

```lm2
document\binary\cmp\cmp_read_s8(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1802)

Source: [cmp.h:471](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_s8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L471)


<a id="method-capi_9f5da3766fb9eceb"></a>
## `cmp_read_sfix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_sfix ( cmp_ctx_t * ctx , int8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_sfix`](../document.lm2#L1400):**

```lm2
document\binary\cmp\cmp_read_sfix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1785)

Source: [cmp.h:470](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_sfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L470)


<a id="method-capi_d523b9e2044b9340"></a>
## `cmp_read_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `@int16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_short ( cmp_ctx_t * ctx , int16_t * s )
```

Reads a signed integer that fits inside a signed short

**Native result:** `bool`.

**Call shape [`cmp_read_short`](../document.lm2#L1319):**

```lm2
document\binary\cmp\cmp_read_short(input_ctx input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1888)

Source: [cmp.h:249](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L249) · [cmp.h:250](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L250)


<a id="method-capi_504de11b9f9bc047"></a>
## `cmp_read_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `@char` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |
| `size` | `@uint32_t` | On entry, capacity of data in bytes; after a successful read, the payload length. A string additionally needs room for its terminating zero. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_str ( cmp_ctx_t * ctx , char * data , uint32_t * size )
```

Reads a string from the backend; according to the spec, the string's data ought to be encoded using UTF-8,

**Native result:** `bool`.

**Call shape [`cmp_read_str`](../document.lm2#L1169):**

```lm2
document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2355)

Source: [cmp.h:299](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L299) · [cmp.h:303](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L303)


<a id="method-capi_9bb4d90b6f6703fd"></a>
## `cmp_read_str_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_str_size ( cmp_ctx_t * ctx , uint32_t * size )
```

Reads a string's size from the backend

**Native result:** `bool`.

**Call shape [`cmp_read_str_size`](../document.lm2#L1668):**

```lm2
document\binary\cmp\cmp_read_str_size(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2336)

Source: [cmp.h:296](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L296) · [cmp.h:297](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_str_size](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L297)


<a id="method-capi_1b61211407a14d2e"></a>
## `cmp_read_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `@uint16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_u16 ( cmp_ctx_t * ctx , uint16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_read_u16`](../document.lm2#L1609):**

```lm2
document\binary\cmp\cmp_read_u16(input_ctx input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2025)

Source: [cmp.h:478](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L478)


<a id="method-capi_1445d21b573fe3c2"></a>
## `cmp_read_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `@uint32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_u32 ( cmp_ctx_t * ctx , uint32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_read_u32`](../document.lm2#L1628):**

```lm2
document\binary\cmp\cmp_read_u32(input_ctx input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2040)

Source: [cmp.h:479](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L479)


<a id="method-capi_f8486ef0446b8ffb"></a>
## `cmp_read_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `l` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_u64 ( cmp_ctx_t * ctx , uint64_t * l )
```

**Native result:** `bool`.

**Call shape [`cmp_read_u64`](../document.lm2#L1680):**

```lm2
document\binary\cmp\cmp_read_u64(input_ctx input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2055)

Source: [cmp.h:480](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L480)


<a id="method-capi_40373d7d56baa04c"></a>
## `cmp_read_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_u8 ( cmp_ctx_t * ctx , uint8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_u8`](../document.lm2#L1730):**

```lm2
document\binary\cmp\cmp_read_u8(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2010)

Source: [cmp.h:477](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L477)


<a id="method-capi_92e1efb8f0fc47e9"></a>
## `cmp_read_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_uchar ( cmp_ctx_t * ctx , uint8_t * c )
```

Reads an unsigned integer that fits inside an unsigned char

**Native result:** `bool`.

**Call shape [`cmp_read_uchar`](../document.lm2#L1737):**

```lm2
document\binary\cmp\cmp_read_uchar(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2070)

Source: [cmp.h:261](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L261) · [cmp.h:262](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L262)


<a id="method-capi_c857101430b93cef"></a>
## `cmp_read_ufix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ufix ( cmp_ctx_t * ctx , uint8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ufix`](../document.lm2#L1743):**

```lm2
document\binary\cmp\cmp_read_ufix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2006)

Source: [cmp.h:476](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ufix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L476)


<a id="method-capi_c2464ea62f5b12dc"></a>
## `cmp_read_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `@uint32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_uint ( cmp_ctx_t * ctx , uint32_t * i )
```

Reads an unsigned integer that fits inside an unsigned int

**Native result:** `bool`.

**Call shape [`cmp_read_uint`](../document.lm2#L1635):**

```lm2
document\binary\cmp\cmp_read_uint(input_ctx input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2131)

Source: [cmp.h:267](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L267) · [cmp.h:268](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L268)


<a id="method-capi_2392dc9b597689fa"></a>
## `cmp_read_uinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_uinteger ( cmp_ctx_t * ctx , uint64_t * u )
```

Reads an unsigned integer

**Native result:** `bool`.

**Call shape [`cmp_read_uinteger`](../document.lm2#L1692):**

```lm2
document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2228)

Source: [cmp.h:273](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L273) · [cmp.h:274](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L274)


<a id="method-capi_ce937626b4f2408a"></a>
## `cmp_read_ulong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ulong ( cmp_ctx_t * ctx , uint64_t * u )
```

Reads an unsigned integer that fits inside an unsigned long

**Native result:** `bool`.

**Call shape [`cmp_read_ulong`](../document.lm2#L1699):**

```lm2
document\binary\cmp\cmp_read_ulong(input_ctx input_u)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2175)

Source: [cmp.h:270](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L270) · [cmp.h:271](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L271)


<a id="method-capi_3565f87b8344c943"></a>
## `cmp_read_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `@uint16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ushort ( cmp_ctx_t * ctx , uint16_t * s )
```

Reads an unsigned integer that fits inside an unsigned short

**Native result:** `bool`.

**Call shape [`cmp_read_ushort`](../document.lm2#L1616):**

```lm2
document\binary\cmp\cmp_read_ushort(input_ctx input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2096)

Source: [cmp.h:264](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L264) · [cmp.h:265](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_read_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L265)


<a id="method-capi_5b63fc542c28038f"></a>
## `cmp_skip_object`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

Skips the next object from the backend. If that object is an array or map, this function will: - If `obj` is not `NULL`, fill in `obj` with that object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

**Native result:** `bool`.

**Call shape [`cmp_skip_object`](../document.lm2#L1191):**

```lm2
document\binary\cmp\cmp_skip_object(input_ctx input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2715)

Source: [cmp.h:326](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L326) · [cmp.h:336](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)


<a id="method-capi_493d9dc6212d2306"></a>
## `cmp_skip_object_flat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object_flat ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

This is similar to `cmp_skip_object`, except it tolerates flat arrays and maps. If when skipping such an array or map this function encounters another array/map, it will: - If `obj` is not `NULL`, fill in `obj` with that (nested) object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

WARNING: This can cause your application to spend an unbounded amount of
time reading nested data structures.  Unless you completely trust
the data source, you should use `cmp_skip_object`.

**Native result:** `bool`.

**Call shape [`cmp_skip_object_flat`](../document.lm2#L1201):**

```lm2
document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2773)

Source: [cmp.h:338](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L338) · [cmp.h:353](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object_flat](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)


<a id="method-capi_9526864fafb9fcc2"></a>
## `cmp_skip_object_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `limit` | `uint32_t` | Maximum allowed nesting depth while skipping a MessagePack object. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object_limit ( cmp_ctx_t * ctx , cmp_object_t * obj , uint32_t limit ) __attribute__ ( ( deprecated ) )
```

WARNING: THIS FUNCTION IS DEPRECATED AND WILL BE REMOVED IN A FUTURE RELEASE

There is no way to track depths across elements without allocation.  For
example, an array constructed as: `[ [] [] [] [] [] [] [] [] [] [] ]`
should be able to be skipped with `cmp_skip_object_limit(&cmp, &obj, 2)`.
However, because we cannot track depth across the elements, there's no way
to reset it after descending down into each element.

This is similar to `cmp_skip_object`, except it tolerates up to `limit`
levels of nesting.  For example, in order to skip an array that contains a
map, call `cmp_skip_object_limit(ctx, &obj, 2)`.  Or in other words,
`cmp_skip_object(ctx, &obj)` acts similarly to `cmp_skip_object_limit(ctx,
&obj, 0)`

Specifically, `limit` refers to depth, not breadth.  So in order to skip an
array that contains two arrays that each contain 3 strings, you would call
`cmp_skip_object_limit(ctx, &obj, 2).  In order to skip an array that
contains 4 arrays that each contain 1 string, you would still call
`cmp_skip_object_limit(ctx, &obj, 2).

**Native result:** `bool`.

**Call shape [`cmp_skip_object_limit`](../document.lm2#L1216):**

```lm2
document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2941)

Source: [cmp.h:365](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L365) · [cmp.h:386](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object_limit](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)


<a id="method-capi_0db799b62e5aa7c1"></a>
## `cmp_skip_object_no_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object_no_limit ( cmp_ctx_t * ctx )
```

This is similar to `cmp_skip_object`, except it will continually skip nested data structures.

WARNING: This can cause your application to spend an unbounded amount of
time reading nested data structures.  Unless you completely trust
the data source, you should use `cmp_skip_object`.

**Native result:** `bool`.

**Call shape [`cmp_skip_object_no_limit`](../document.lm2#L2190):**

```lm2
document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2864)

Source: [cmp.h:355](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L355) · [cmp.h:363](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object_no_limit](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)


<a id="method-capi_09dcba533d2ecf6b"></a>
## `cmp_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `const_char_ptr`.

```c
const char * cmp_strerror ( cmp_ctx_t * ctx )
```

Returns a string description of a CMP context's error

**Native result:** `const char *`.

**Call shape [`cmp_strerror`](../document.lm2#L2174):**

```lm2
document\binary\cmp\cmp_strerror(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-807)

Source: [cmp.h:147](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L147) · [cmp.h:148](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_strerror](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L148)


<a id="method-capi_481dd9eb7c705fb6"></a>
## `cmp_version`

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
uint32_t cmp_version ( void )
```

Returns CMP's version

**Native result:** `uint32_t`.

**Call shape [`cmp_version`](../document.lm2#L2163):**

```lm2
document\binary\cmp\cmp_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [cmp.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-799)

Source: [cmp.h:141](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L141) · [cmp.h:142](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_version](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L142)


<a id="method-capi_798f82f9d92ebb39"></a>
## `cmp_write_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Number of elements declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_array ( cmp_ctx_t * ctx , uint32_t size )
```

Writes an array to the backend.

**Native result:** `bool`.

**Call shape [`cmp_write_array`](../document.lm2#L1808):**

```lm2
document\binary\cmp\cmp_write_array(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1292)

Source: [cmp.h:220](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L220) · [cmp.h:221](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L221)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L221)


<a id="method-capi_aa08e38259e058c3"></a>
## `cmp_write_array16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint16_t` | Number of elements declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_array16 ( cmp_ctx_t * ctx , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_array16`](../document.lm2#L1766):**

```lm2
document\binary\cmp\cmp_write_array16(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1266)

Source: [cmp.h:439](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L439)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_array16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L439)


<a id="method-capi_c7c04a6f37dcd583"></a>
## `cmp_write_array32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Number of elements declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_array32 ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_array32`](../document.lm2#L1814):**

```lm2
document\binary\cmp\cmp_write_array32(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1279)

Source: [cmp.h:440](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L440)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_array32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L440)


<a id="method-capi_f7319ee4b9eb8076"></a>
## `cmp_write_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

Writes binary data to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_bin`](../document.lm2#L799):**

```lm2
document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1249)

Source: [cmp.h:211](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L211) · [cmp.h:212](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L212)


<a id="method-capi_cd257871b9acd186"></a>
## `cmp_write_bin16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin16 ( cmp_ctx_t * ctx , const void * data , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin16`](../document.lm2#L784):**

```lm2
document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1199)

Source: [cmp.h:434](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L434)


<a id="method-capi_d69dafc0201525dd"></a>
## `cmp_write_bin16_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin16_marker ( cmp_ctx_t * ctx , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin16_marker`](../document.lm2#L1772):**

```lm2
document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1186)

Source: [cmp.h:433](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L433)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L433)


<a id="method-capi_cab43d4d75b94f6b"></a>
## `cmp_write_bin32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin32 ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin32`](../document.lm2#L806):**

```lm2
document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1226)

Source: [cmp.h:436](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L436)


<a id="method-capi_529e6dbe75ce9b71"></a>
## `cmp_write_bin32_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin32_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin32_marker`](../document.lm2#L1820):**

```lm2
document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1213)

Source: [cmp.h:435](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L435)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L435)


<a id="method-capi_ddb1239a2dd62fc1"></a>
## `cmp_write_bin8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin8 ( cmp_ctx_t * ctx , const void * data , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin8`](../document.lm2#L820):**

```lm2
document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1172)

Source: [cmp.h:432](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L432)


<a id="method-capi_c450b79a4cd29f78"></a>
## `cmp_write_bin8_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin8_marker ( cmp_ctx_t * ctx , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin8_marker`](../document.lm2#L1936):**

```lm2
document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1161)

Source: [cmp.h:431](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L431)


<a id="method-capi_47d19190a37e840b"></a>
## `cmp_write_bin_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin_marker ( cmp_ctx_t * ctx , uint32_t size )
```

Writes the binary data marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

**Native result:** `bool`.

**Call shape [`cmp_write_bin_marker`](../document.lm2#L1828):**

```lm2
document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1240)

Source: [cmp.h:214](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L214) · [cmp.h:218](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L218)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bin_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L218)


<a id="method-capi_b784a2e284b05fc3"></a>
## `cmp_write_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `native_bool` | Value to encode as a MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bool ( cmp_ctx_t * ctx , bool b )
```

Writes a boolean value to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_bool`](../document.lm2#L1121):**

```lm2
document\binary\cmp\cmp_write_bool(input_ctx input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1006)

Source: [cmp.h:173](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L173) · [cmp.h:174](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L174)


<a id="method-capi_28824b8a4487b1d1"></a>
## `cmp_write_decimal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `double` | Value to encode as a MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_decimal ( cmp_ctx_t * ctx , double d )
```

Writes a floating-point value (either single or double-precision) to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_decimal`](../document.lm2#L833):**

```lm2
document\binary\cmp\cmp_write_decimal(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-983)

Source: [cmp.h:156](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L156) · [cmp.h:161](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L161)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_decimal](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L161)


<a id="method-capi_bcd5e61b1a8445df"></a>
## `cmp_write_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `double` | Value to encode as a MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_double ( cmp_ctx_t * ctx , double d )
```

**Native result:** `bool`.

**Call shape [`cmp_write_double`](../document.lm2#L839):**

```lm2
document\binary\cmp\cmp_write_double(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-964)

Source: [cmp.h:419](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L419)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L419)


<a id="method-capi_3831e1bf4c984107"></a>
## `cmp_write_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

Writes an extended type to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_ext`](../document.lm2#L1070):**

```lm2
document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1558)

Source: [cmp.h:226](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L226) · [cmp.h:227](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L227)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L227)


<a id="method-capi_7e9e698e49a5f143"></a>
## `cmp_write_ext16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext16 ( cmp_ctx_t * ctx , int8_t type , uint16_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext16`](../document.lm2#L1030):**

```lm2
document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1499)

Source: [cmp.h:461](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L461)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L461)


<a id="method-capi_c06d5d9cbbb366bf"></a>
## `cmp_write_ext16_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext16_marker ( cmp_ctx_t * ctx , int8_t type , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext16_marker`](../document.lm2#L1014):**

```lm2
document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1481)

Source: [cmp.h:460](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L460)


<a id="method-capi_616527daebee7c3d"></a>
## `cmp_write_ext32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext32 ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext32`](../document.lm2#L1078):**

```lm2
document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1528)

Source: [cmp.h:464](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L464)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L464)


<a id="method-capi_b0ab43f7200f8dfb"></a>
## `cmp_write_ext32_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext32_marker ( cmp_ctx_t * ctx , int8_t type , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext32_marker`](../document.lm2#L1044):**

```lm2
document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1510)

Source: [cmp.h:463](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L463)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L463)


<a id="method-capi_6bae142263d72eed"></a>
## `cmp_write_ext8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext8 ( cmp_ctx_t * ctx , int8_t type , uint8_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext8`](../document.lm2#L1108):**

```lm2
document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1470)

Source: [cmp.h:458](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L458)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L458)


<a id="method-capi_2e618ed425a6381b"></a>
## `cmp_write_ext8_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext8_marker ( cmp_ctx_t * ctx , int8_t type , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext8_marker`](../document.lm2#L1092):**

```lm2
document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1454)

Source: [cmp.h:457](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L457)


<a id="method-capi_abf4f14fe8d5eb9b"></a>
## `cmp_write_ext_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext_marker ( cmp_ctx_t * ctx , int8_t type , uint32_t size )
```

Writes the extended type marker to the backend. This is useful if you want to write the type's data in chunks instead of a single shot.

**Native result:** `bool`.

**Call shape [`cmp_write_ext_marker`](../document.lm2#L1053):**

```lm2
document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1539)

Source: [cmp.h:230](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L230) · [cmp.h:234](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L234)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ext_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L234)


<a id="method-capi_a983a6e7bdc377da"></a>
## `cmp_write_false`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_false ( cmp_ctx_t * ctx )
```

Writes false to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_false`](../document.lm2#L2196):**

```lm2
document\binary\cmp\cmp_write_false(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1002)

Source: [cmp.h:170](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L170) · [cmp.h:171](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L171)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_false](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L171)


<a id="method-capi_5591b46df7cfe23f"></a>
## `cmp_write_fixarray`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint8_t` | Number of elements declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixarray ( cmp_ctx_t * ctx , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixarray`](../document.lm2#L1942):**

```lm2
document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1258)

Source: [cmp.h:438](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L438)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixarray](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L438)


<a id="method-capi_8a2bfaef832b60d8"></a>
## `cmp_write_fixext1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext1 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext1`](../document.lm2#L972):**

```lm2
document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1355)

Source: [cmp.h:447](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L447)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext1](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L447)


<a id="method-capi_b1b62887f7b19663"></a>
## `cmp_write_fixext16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext16 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext16`](../document.lm2#L979):**

```lm2
document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1443)

Source: [cmp.h:455](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L455)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L455)


<a id="method-capi_b4e503628c013b0a"></a>
## `cmp_write_fixext16_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext16_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext16_marker`](../document.lm2#L934):**

```lm2
document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1432)

Source: [cmp.h:454](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L454)


<a id="method-capi_ba41197947096747"></a>
## `cmp_write_fixext1_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext1_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext1_marker`](../document.lm2#L940):**

```lm2
document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1344)

Source: [cmp.h:446](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext1_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L446)


<a id="method-capi_2a800ce247d9cbdc"></a>
## `cmp_write_fixext2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext2 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext2`](../document.lm2#L986):**

```lm2
document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1377)

Source: [cmp.h:449](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext2](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L449)


<a id="method-capi_7af59ec3d236ee05"></a>
## `cmp_write_fixext2_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext2_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext2_marker`](../document.lm2#L946):**

```lm2
document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1366)

Source: [cmp.h:448](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext2_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L448)


<a id="method-capi_bbaa73d8af176a04"></a>
## `cmp_write_fixext4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext4 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext4`](../document.lm2#L993):**

```lm2
document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1399)

Source: [cmp.h:451](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L451)


<a id="method-capi_f799e18d25c89f2f"></a>
## `cmp_write_fixext4_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext4_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext4_marker`](../document.lm2#L952):**

```lm2
document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1388)

Source: [cmp.h:450](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext4_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L450)


<a id="method-capi_d4609ac2e34c47af"></a>
## `cmp_write_fixext8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const_void_ptr` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext8 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext8`](../document.lm2#L1000):**

```lm2
document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1421)

Source: [cmp.h:453](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L453)


<a id="method-capi_1a28b87a4ad856e7"></a>
## `cmp_write_fixext8_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext8_marker ( cmp_ctx_t * ctx , int8_t type )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext8_marker`](../document.lm2#L958):**

```lm2
document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1410)

Source: [cmp.h:452](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L452)


<a id="method-capi_36a44cbd4e0e9502"></a>
## `cmp_write_fixmap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint8_t` | Number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixmap ( cmp_ctx_t * ctx , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixmap`](../document.lm2#L1948):**

```lm2
document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1301)

Source: [cmp.h:442](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixmap](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L442)


<a id="method-capi_4d65966295a18e77"></a>
## `cmp_write_fixstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_char_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixstr ( cmp_ctx_t * ctx , const char * data , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixstr`](../document.lm2#L763):**

```lm2
document\binary\cmp\cmp_write_fixstr(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1028)

Source: [cmp.h:423](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixstr](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L423)


<a id="method-capi_cee901a9b04e0b15"></a>
## `cmp_write_fixstr_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixstr_marker ( cmp_ctx_t * ctx , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixstr_marker`](../document.lm2#L1954):**

```lm2
document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1020)

Source: [cmp.h:422](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_fixstr_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L422)


<a id="method-capi_03a5dad719bd7c3b"></a>
## `cmp_write_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `f` | `float` | Value to encode as a MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_float ( cmp_ctx_t * ctx , float f )
```

**Native result:** `bool`.

**Call shape [`cmp_write_float`](../document.lm2#L851):**

```lm2
document\binary\cmp\cmp_write_float(input_ctx input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-941)

Source: [cmp.h:418](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L418)


<a id="method-capi_c92bc0c0b3b53402"></a>
## `cmp_write_integer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `int64_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_integer ( cmp_ctx_t * ctx , int64_t d )
```

Writes a signed integer to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_integer`](../document.lm2#L888):**

```lm2
document\binary\cmp\cmp_write_integer(input_ctx input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-874)

Source: [cmp.h:150](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L150) · [cmp.h:151](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_integer](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L151)


<a id="method-capi_587d1535266d2638"></a>
## `cmp_write_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_map ( cmp_ctx_t * ctx , uint32_t size )
```

Writes a map to the backend.

**Native result:** `bool`.

**Call shape [`cmp_write_map`](../document.lm2#L1835):**

```lm2
document\binary\cmp\cmp_write_map(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1335)

Source: [cmp.h:223](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L223) · [cmp.h:224](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L224)


<a id="method-capi_24493c349a6ed228"></a>
## `cmp_write_map16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint16_t` | Number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_map16 ( cmp_ctx_t * ctx , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_map16`](../document.lm2#L1778):**

```lm2
document\binary\cmp\cmp_write_map16(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1309)

Source: [cmp.h:443](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_map16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L443)


<a id="method-capi_dd7be8ae41042fa6"></a>
## `cmp_write_map32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_map32 ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_map32`](../document.lm2#L1841):**

```lm2
document\binary\cmp\cmp_write_map32(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1322)

Source: [cmp.h:444](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_map32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L444)


<a id="method-capi_d96adb997b6fc456"></a>
## `cmp_write_nfix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `int8_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_nfix ( cmp_ctx_t * ctx , int8_t c )
```

**Native result:** `bool`.

**Call shape [`cmp_write_nfix`](../document.lm2#L911):**

```lm2
document\binary\cmp\cmp_write_nfix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-822)

Source: [cmp.h:403](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_nfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L403)


<a id="method-capi_8a6b8dfd0594c33f"></a>
## `cmp_write_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_nil ( cmp_ctx_t * ctx )
```

Writes NULL to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_nil`](../document.lm2#L2202):**

```lm2
document\binary\cmp\cmp_write_nil(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-994)

Source: [cmp.h:164](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L164) · [cmp.h:165](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L165)


<a id="method-capi_d9ddecef8467c90d"></a>
## `cmp_write_object`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_object ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

Writes an object to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_object`](../document.lm2#L1229):**

```lm2
document\binary\cmp\cmp_write_object(input_ctx input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1577)

Source: [cmp.h:236](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L236) · [cmp.h:237](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L237)


<a id="method-capi_48b11c380099c404"></a>
## `cmp_write_object_v4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@const_cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_object_v4 ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

Writes an object to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries.

**Native result:** `bool`.

**Call shape [`cmp_write_object_v4`](../document.lm2#L1237):**

```lm2
document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1671)

Source: [cmp.h:239](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L239) · [cmp.h:244](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_object_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L244)


<a id="method-capi_eedd40dad7a83583"></a>
## `cmp_write_pfix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `uint8_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_pfix ( cmp_ctx_t * ctx , uint8_t c )
```

**Native result:** `bool`.

**Call shape [`cmp_write_pfix`](../document.lm2#L1913):**

```lm2
document\binary\cmp\cmp_write_pfix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-814)

Source: [cmp.h:402](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_pfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L402)


<a id="method-capi_1fbec8cea52790c4"></a>
## `cmp_write_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `int16_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_s16 ( cmp_ctx_t * ctx , int16_t s )
```

**Native result:** `bool`.

**Call shape [`cmp_write_s16`](../document.lm2#L863):**

```lm2
document\binary\cmp\cmp_write_s16(input_ctx input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-847)

Source: [cmp.h:407](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L407)


<a id="method-capi_25953c1b0b0d750b"></a>
## `cmp_write_s32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `int32_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_s32 ( cmp_ctx_t * ctx , int32_t i )
```

**Native result:** `bool`.

**Call shape [`cmp_write_s32`](../document.lm2#L875):**

```lm2
document\binary\cmp\cmp_write_s32(input_ctx input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-856)

Source: [cmp.h:408](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L408)


<a id="method-capi_3d24718fc35f3030"></a>
## `cmp_write_s64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `l` | `int64_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_s64 ( cmp_ctx_t * ctx , int64_t l )
```

**Native result:** `bool`.

**Call shape [`cmp_write_s64`](../document.lm2#L899):**

```lm2
document\binary\cmp\cmp_write_s64(input_ctx input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-865)

Source: [cmp.h:409](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L409)


<a id="method-capi_50867ca57f36e0f1"></a>
## `cmp_write_s8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `int8_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_s8 ( cmp_ctx_t * ctx , int8_t c )
```

**Native result:** `bool`.

**Call shape [`cmp_write_s8`](../document.lm2#L917):**

```lm2
document\binary\cmp\cmp_write_s8(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-840)

Source: [cmp.h:406](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_s8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L406)


<a id="method-capi_c8ff0112bfdd724f"></a>
## `cmp_write_sfix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `int8_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_sfix ( cmp_ctx_t * ctx , int8_t c )
```

**Native result:** `bool`.

**Call shape [`cmp_write_sfix`](../document.lm2#L923):**

```lm2
document\binary\cmp\cmp_write_sfix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-830)

Source: [cmp.h:405](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_sfix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L405)


<a id="method-capi_d98cbbd83f8b4c6f"></a>
## `cmp_write_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_char_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

Writes a string to the backend; according to the MessagePack spec, this must be encoded using UTF-8, but CMP leaves that job up to the programmer.

**Native result:** `bool`.

**Call shape [`cmp_write_str`](../document.lm2#L732):**

```lm2
document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1141)

Source: [cmp.h:182](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L182) · [cmp.h:186](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L186)


<a id="method-capi_82f40d3ba4b38e2a"></a>
## `cmp_write_str16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_char_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str16 ( cmp_ctx_t * ctx , const char * data , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str16`](../document.lm2#L716):**

```lm2
document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1080)

Source: [cmp.h:427](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L427)


<a id="method-capi_9345929c8d49aee0"></a>
## `cmp_write_str16_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str16_marker ( cmp_ctx_t * ctx , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str16_marker`](../document.lm2#L1784):**

```lm2
document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1067)

Source: [cmp.h:426](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L426)


<a id="method-capi_3313000eb1c39f14"></a>
## `cmp_write_str32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_char_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str32 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str32`](../document.lm2#L739):**

```lm2
document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1107)

Source: [cmp.h:429](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L429)


<a id="method-capi_9b05a96305eddb4b"></a>
## `cmp_write_str32_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str32_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str32_marker`](../document.lm2#L1847):**

```lm2
document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1094)

Source: [cmp.h:428](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L428)


<a id="method-capi_c63e11c28651fd46"></a>
## `cmp_write_str8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_char_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str8 ( cmp_ctx_t * ctx , const char * data , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str8`](../document.lm2#L770):**

```lm2
document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1053)

Source: [cmp.h:425](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L425)


<a id="method-capi_8096cbc1ca38e988"></a>
## `cmp_write_str8_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str8_marker ( cmp_ctx_t * ctx , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str8_marker`](../document.lm2#L1960):**

```lm2
document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1042)

Source: [cmp.h:424](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L424)


<a id="method-capi_43010949c1792447"></a>
## `cmp_write_str_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str_marker ( cmp_ctx_t * ctx , uint32_t size )
```

Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

**Native result:** `bool`.

**Call shape [`cmp_write_str_marker`](../document.lm2#L1855):**

```lm2
document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1121)

Source: [cmp.h:196](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L196) · [cmp.h:200](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L200)


<a id="method-capi_1eeba44b5b193d99"></a>
## `cmp_write_str_marker_v4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str_marker_v4 ( cmp_ctx_t * ctx , uint32_t size )
```

Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

**Native result:** `bool`.

**Call shape [`cmp_write_str_marker_v4`](../document.lm2#L1864):**

```lm2
document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1132)

Source: [cmp.h:202](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L202) · [cmp.h:209](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str_marker_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L209)


<a id="method-capi_49aca786596f7d3c"></a>
## `cmp_write_str_v4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const_char_ptr` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str_v4 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

Writes a string to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

**Native result:** `bool`.

**Call shape [`cmp_write_str_v4`](../document.lm2#L749):**

```lm2
document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1152)

Source: [cmp.h:188](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L188) · [cmp.h:194](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_str_v4](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L194)


<a id="method-capi_b8a09e70b3398efd"></a>
## `cmp_write_true`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_true ( cmp_ctx_t * ctx )
```

Writes true to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_true`](../document.lm2#L2208):**

```lm2
document\binary\cmp\cmp_write_true(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-998)

Source: [cmp.h:167](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L167) · [cmp.h:168](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_true](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L168)


<a id="method-capi_58d3858325613e12"></a>
## `cmp_write_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `uint16_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_u16 ( cmp_ctx_t * ctx , uint16_t s )
```

**Native result:** `bool`.

**Call shape [`cmp_write_u16`](../document.lm2#L1755):**

```lm2
document\binary\cmp\cmp_write_u16(input_ctx input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-900)

Source: [cmp.h:413](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L413)


<a id="method-capi_21fdd4ba2f3b4552"></a>
## `cmp_write_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `uint32_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_u32 ( cmp_ctx_t * ctx , uint32_t i )
```

**Native result:** `bool`.

**Call shape [`cmp_write_u32`](../document.lm2#L1796):**

```lm2
document\binary\cmp\cmp_write_u32(input_ctx input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-909)

Source: [cmp.h:414](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L414)


<a id="method-capi_043abc8fada47c4b"></a>
## `cmp_write_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `l` | `uint64_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_u64 ( cmp_ctx_t * ctx , uint64_t l )
```

**Native result:** `bool`.

**Call shape [`cmp_write_u64`](../document.lm2#L1876):**

```lm2
document\binary\cmp\cmp_write_u64(input_ctx input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-918)

Source: [cmp.h:415](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u64](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L415)


<a id="method-capi_cb8543a1759378ee"></a>
## `cmp_write_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `uint8_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_u8 ( cmp_ctx_t * ctx , uint8_t c )
```

**Native result:** `bool`.

**Call shape [`cmp_write_u8`](../document.lm2#L1919):**

```lm2
document\binary\cmp\cmp_write_u8(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-893)

Source: [cmp.h:412](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L412)


<a id="method-capi_ddda511c45fb181c"></a>
## `cmp_write_u8_as_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `uint8_t` | Value to encode as a MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_u8_as_bool ( cmp_ctx_t * ctx , uint8_t b )
```

Writes an unsigned char's value to the backend as a boolean. This is useful if you are using a different boolean type in your application.

**Native result:** `bool`.

**Call shape [`cmp_write_u8_as_bool`](../document.lm2#L1902):**

```lm2
document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1013)

Source: [cmp.h:176](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L176) · [cmp.h:180](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_u8_as_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L180)


<a id="method-capi_2ac5310d4e9e3df0"></a>
## `cmp_write_ufix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `uint8_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ufix ( cmp_ctx_t * ctx , uint8_t c )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ufix`](../document.lm2#L1925):**

```lm2
document\binary\cmp\cmp_write_ufix(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-889)

Source: [cmp.h:411](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_ufix](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L411)


<a id="method-capi_5ad8b72c153de5cf"></a>
## `cmp_write_uinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `u` | `uint64_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_uinteger ( cmp_ctx_t * ctx , uint64_t u )
```

Writes an unsigned integer to the backend

**Native result:** `bool`.

**Call shape [`cmp_write_uinteger`](../document.lm2#L1888):**

```lm2
document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cmp.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-927)

Source: [cmp.h:153](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L153) · [cmp.h:154](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_write_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L154)
