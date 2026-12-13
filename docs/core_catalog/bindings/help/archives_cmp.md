# archives:cmp — method reference

Pinned source version: `v20`. License: MIT.

<a id="example"></a>
## LMX example · `cmp_mp_version`

A peer uses revision 5 of the MessagePack format. Check which revision CMP supports.

```lm2
MessagePackRevision:
    return: uint32_t
    run:
        return: document\binary\cmp\cmp_mp_version()
```

The function returns 5. This is the format revision. CMP releases have their own numbering.

[`cmp_mp_version`](#method-capi_08f8746b69de6589)

## Practical examples

- [Write and read a MessagePack array](#scenario-more_data_cmp_messagepack)

## Function examples

[`cmp_object_is_long`](#worked-capi_46221a274e9be8e1) · [`cmp_write_bool`](#worked-capi_b784a2e284b05fc3) · [`cmp_write_integer`](#worked-capi_c92bc0c0b3b53402) · [`cmp_write_map`](#worked-capi_587d1535266d2638)

[`cmp_write_nil`](#worked-capi_8a6b8dfd0594c33f)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_3fede6602bf80f33"></a>
## `cmp_init`

Initializes a CMP context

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

**Native result:** `void`.

**Call shape [`cmp_init`](../document.lm2#L1187):**

```lm2
document\binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
```

<details>
<summary>Details from the library documentation</summary>

If you don't intend to read, `read` may be NULL, but calling `*read*`
functions will crash; there is no check.

`skip` may be NULL, in which case skipping functions will use `read`.

If you don't intend to write, `write` may be NULL, but calling `*write*`
functions will crash; there is no check.

</details>

**C implementation:** [cmp.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-789)

Source: [cmp.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-126) · [LMX adapter: document.lm2:1173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1173) · [cmp.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-137) · [LMX adapter: document.lm2:1173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:137 (cmp: cmp_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-137) · [LMX adapter: document.lm2:1173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1173)


<a id="method-capi_08f8746b69de6589"></a>
## `cmp_mp_version`

Returns the MessagePack version employed by CMP

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
uint32_t cmp_mp_version ( void )
```

**Native result:** `uint32_t`.

**Call shape [`cmp_mp_version`](../document.lm2#L2338):**

```lm2
document\binary\cmp\cmp_mp_version()
```

**C implementation:** [cmp.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-803)

Source: [cmp.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-144) · [LMX adapter: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2332) · [cmp.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-145) · [LMX adapter: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2332)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:145 (cmp: cmp_mp_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-145) · [LMX adapter: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2332)


<a id="method-capi_a349d6df85ff3434"></a>
## `cmp_object_as_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the element count declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_array ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_array`](../document.lm2#L2277):**

```lm2
document\binary\cmp\cmp_object_as_array(input_obj input_size)
```

**C implementation:** [cmp.c:3467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3467)

Source: [cmp.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-546) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:546 (cmp: cmp_object_as_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-546) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)


<a id="method-capi_3f4e9f8a777e8c8f"></a>
## `cmp_object_as_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_bin ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_bin`](../document.lm2#L2283):**

```lm2
document\binary\cmp\cmp_object_as_bin(input_obj input_size)
```

**C implementation:** [cmp.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3455)

Source: [cmp.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-545) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:545 (cmp: cmp_object_as_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-545) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)


<a id="method-capi_20e4b5ec0be71f3b"></a>
## `cmp_object_as_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `b` | `@native_bool` | Destination receiving the decoded MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_bool ( const cmp_object_t * obj , bool * b )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_bool`](../document.lm2#L2240):**

```lm2
document\binary\cmp\cmp_object_as_bool(input_obj input_b)
```

**C implementation:** [cmp.c:3429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3429)

Source: [cmp.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-543) · [LMX adapter: document.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:543 (cmp: cmp_object_as_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-543) · [LMX adapter: document.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2233)


<a id="method-capi_b55fc75e15ec4e10"></a>
## `cmp_object_as_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_char ( const cmp_object_t * obj , int8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_char`](../document.lm2#L2214):**

```lm2
document\binary\cmp\cmp_object_as_char(input_obj input_c)
```

**C implementation:** [cmp.c:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3223)

Source: [cmp.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-531) · [LMX adapter: document.lm2:2206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2206)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:531 (cmp: cmp_object_as_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-531) · [LMX adapter: document.lm2:2206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2206)


<a id="method-capi_f663c09d77551222"></a>
## `cmp_object_as_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `d` | `@double` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_double ( const cmp_object_t * obj , double * d )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_double`](../document.lm2#L2143):**

```lm2
document\binary\cmp\cmp_object_as_double(input_obj input_d)
```

**C implementation:** [cmp.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3419)

Source: [cmp.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-542) · [LMX adapter: document.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2136)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:542 (cmp: cmp_object_as_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-542) · [LMX adapter: document.lm2:2136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2136)


<a id="method-capi_099616cade140962"></a>
## `cmp_object_as_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `type` | `@int8_t` | Destination receiving the signed MessagePack extension type tag. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_ext ( const cmp_object_t * obj , int8_t * type , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_ext`](../document.lm2#L2228):**

```lm2
document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
```

**C implementation:** [cmp.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3491)

Source: [cmp.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-548) · [LMX adapter: document.lm2:2219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2219)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:548 (cmp: cmp_object_as_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-548) · [LMX adapter: document.lm2:2219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2219)


<a id="method-capi_6b360e7e2776082f"></a>
## `cmp_object_as_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `f` | `@float` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_float ( const cmp_object_t * obj , float * f )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_float`](../document.lm2#L2155):**

```lm2
document\binary\cmp\cmp_object_as_float(input_obj input_f)
```

**C implementation:** [cmp.c:3410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3410)

Source: [cmp.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-541) · [LMX adapter: document.lm2:2148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:541 (cmp: cmp_object_as_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-541) · [LMX adapter: document.lm2:2148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2148)


<a id="method-capi_d80f076aa2057ba9"></a>
## `cmp_object_as_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `i` | `@int32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_int ( const cmp_object_t * obj , int32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_int`](../document.lm2#L2181):**

```lm2
document\binary\cmp\cmp_object_as_int(input_obj input_i)
```

**C implementation:** [cmp.c:3269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3269)

Source: [cmp.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-533) · [LMX adapter: document.lm2:2173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:533 (cmp: cmp_object_as_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-533) · [LMX adapter: document.lm2:2173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2173)


<a id="method-capi_0fc31368ad0faa54"></a>
## `cmp_object_as_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_long ( const cmp_object_t * obj , int64_t * d )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_long`](../document.lm2#L2194):**

```lm2
document\binary\cmp\cmp_object_as_long(input_obj input_d)
```

**C implementation:** [cmp.c:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3301)

Source: [cmp.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-534) · [LMX adapter: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:534 (cmp: cmp_object_as_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-534) · [LMX adapter: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2186)


<a id="method-capi_1b573a2e8fa7660f"></a>
## `cmp_object_as_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_map ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_map`](../document.lm2#L2289):**

```lm2
document\binary\cmp\cmp_object_as_map(input_obj input_size)
```

**C implementation:** [cmp.c:3479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3479)

Source: [cmp.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-547) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:547 (cmp: cmp_object_as_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-547) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)


<a id="method-capi_d654b1afb8f02b91"></a>
## `cmp_object_as_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `s` | `@int16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_short ( const cmp_object_t * obj , int16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_short`](../document.lm2#L2168):**

```lm2
document\binary\cmp\cmp_object_as_short(input_obj input_s)
```

**C implementation:** [cmp.c:3243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3243)

Source: [cmp.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-532) · [LMX adapter: document.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:532 (cmp: cmp_object_as_short)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-532) · [LMX adapter: document.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2160)


<a id="method-capi_442eb744dfa1c7d2"></a>
## `cmp_object_as_sinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_sinteger ( const cmp_object_t * obj , int64_t * d )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_sinteger`](../document.lm2#L2201):**

```lm2
document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
```

**C implementation:** [cmp.c:3339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3339)

Source: [cmp.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-535) · [LMX adapter: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:535 (cmp: cmp_object_as_sinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-535) · [LMX adapter: document.lm2:2186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2186)


<a id="method-capi_fa39518565586329"></a>
## `cmp_object_as_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_str ( const cmp_object_t * obj , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_str`](../document.lm2#L2295):**

```lm2
document\binary\cmp\cmp_object_as_str(input_obj input_size)
```

**C implementation:** [cmp.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3442)

Source: [cmp.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-544) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:544 (cmp: cmp_object_as_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-544) · [LMX adapter: document.lm2:2270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2270)


<a id="method-capi_3007fc834a02c3ff"></a>
## `cmp_object_as_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_uchar ( const cmp_object_t * obj , uint8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_uchar`](../document.lm2#L2328):**

```lm2
document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
```

**C implementation:** [cmp.c:3343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3343)

Source: [cmp.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-536) · [LMX adapter: document.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2320)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:536 (cmp: cmp_object_as_uchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-536) · [LMX adapter: document.lm2:2320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2320)


<a id="method-capi_883053314cf11aa8"></a>
## `cmp_object_as_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `i` | `@uint32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_uint ( const cmp_object_t * obj , uint32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_uint`](../document.lm2#L2266):**

```lm2
document\binary\cmp\cmp_object_as_uint(input_obj input_i)
```

**C implementation:** [cmp.c:3368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3368)

Source: [cmp.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-538) · [LMX adapter: document.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:538 (cmp: cmp_object_as_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-538) · [LMX adapter: document.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2258)


<a id="method-capi_fdcd079d931ab1d3"></a>
## `cmp_object_as_uinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_uinteger ( const cmp_object_t * obj , uint64_t * u )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_uinteger`](../document.lm2#L2308):**

```lm2
document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
```

**C implementation:** [cmp.c:3405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3405)

Source: [cmp.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-540) · [LMX adapter: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:540 (cmp: cmp_object_as_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-540) · [LMX adapter: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2300)


<a id="method-capi_6d6babbc95cdf40b"></a>
## `cmp_object_as_ulong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_ulong ( const cmp_object_t * obj , uint64_t * u )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_ulong`](../document.lm2#L2315):**

```lm2
document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
```

**C implementation:** [cmp.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3385)

Source: [cmp.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-539) · [LMX adapter: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:539 (cmp: cmp_object_as_ulong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-539) · [LMX adapter: document.lm2:2300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2300)


<a id="method-capi_6a6599d19c1ae86e"></a>
## `cmp_object_as_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `s` | `@uint16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_as_ushort ( const cmp_object_t * obj , uint16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_object_as_ushort`](../document.lm2#L2253):**

```lm2
document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
```

**C implementation:** [cmp.c:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3354)

Source: [cmp.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-537) · [LMX adapter: document.lm2:2245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2245)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:537 (cmp: cmp_object_as_ushort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-537) · [LMX adapter: document.lm2:2245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2245)


<a id="method-capi_91b77528e98c2eed"></a>
## `cmp_object_is_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_array ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_array`](../document.lm2#L2405):**

```lm2
document\binary\cmp\cmp_object_is_array(input_obj)
```

**C implementation:** [cmp.c:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3185)

Source: [cmp.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-527) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:527 (cmp: cmp_object_is_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-527) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_f72b4aa6c9a1cfce"></a>
## `cmp_object_is_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_bin ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_bin`](../document.lm2#L2410):**

```lm2
document\binary\cmp\cmp_object_is_bin(input_obj)
```

**C implementation:** [cmp.c:3174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3174)

Source: [cmp.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-526) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:526 (cmp: cmp_object_is_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-526) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_00fbcc382aa185d3"></a>
## `cmp_object_is_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_bool ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_bool`](../document.lm2#L2415):**

```lm2
document\binary\cmp\cmp_object_is_bool(input_obj)
```

**C implementation:** [cmp.c:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3155)

Source: [cmp.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-524) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:524 (cmp: cmp_object_is_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-524) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_ad8d08967e7cc141"></a>
## `cmp_object_is_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_char ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_char`](../document.lm2#L2420):**

```lm2
document\binary\cmp\cmp_object_is_char(input_obj)
```

**C implementation:** [cmp.c:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3033)

Source: [cmp.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-511) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:511 (cmp: cmp_object_is_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-511) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_56eefb40807336ef"></a>
## `cmp_object_is_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_double ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_double`](../document.lm2#L2425):**

```lm2
document\binary\cmp\cmp_object_is_double(input_obj)
```

**C implementation:** [cmp.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3141)

Source: [cmp.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-522) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:522 (cmp: cmp_object_is_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-522) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_01aefe347850432f"></a>
## `cmp_object_is_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_ext ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_ext`](../document.lm2#L2430):**

```lm2
document\binary\cmp\cmp_object_is_ext(input_obj)
```

**C implementation:** [cmp.c:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3207)

Source: [cmp.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-529) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:529 (cmp: cmp_object_is_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-529) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_92faedb4bd201a55"></a>
## `cmp_object_is_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_float ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_float`](../document.lm2#L2435):**

```lm2
document\binary\cmp\cmp_object_is_float(input_obj)
```

**C implementation:** [cmp.c:3134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3134)

Source: [cmp.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-521) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:521 (cmp: cmp_object_is_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-521) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_17b1de9630b7c7c5"></a>
## `cmp_object_is_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_int ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_int`](../document.lm2#L2440):**

```lm2
document\binary\cmp\cmp_object_is_int(input_obj)
```

**C implementation:** [cmp.c:3054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3054)

Source: [cmp.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-513) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:513 (cmp: cmp_object_is_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-513) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_46221a274e9be8e1"></a>
## `cmp_object_is_long`

Inspect the type tag of an already decoded MessagePack object. The predicate accepts the signed integer encodings NEGATIVE_FIXNUM, SINT8, SINT16, SINT32 and SINT64. It does not read bytes from a stream or convert the stored value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Pointer to an initialized cmp_object_t whose type tag is inspected. The object is not changed. |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_long ( const cmp_object_t * obj )
```

**Result:** true for the five signed integer encodings listed above; false for every other type tag, including unsigned encodings.

**C usage example:**

```c
cmp_object_t object = {0};
object.type = CMP_TYPE_SINT32;
object.as.s32 = 42;
bool is_signed = cmp_object_is_long(&object); /* true */
```

Initialize all fields used by the example before reading them.

**Call shape [`cmp_object_is_long`](../document.lm2#L2451):**

```lm2
document\binary\cmp\cmp_object_is_long(input_obj)
```

<a id="worked-capi_46221a274e9be8e1"></a>
**LMX example · `cmp_object_is_long`**

Record the answer from `cmp_object_is_long` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_object_is_long(obj)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [cmp.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3066)

Source: [cmp.c:3066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3066) · [cmp.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-514) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:514 (cmp: cmp_object_is_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-514) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_21d879cc75dcaa27"></a>
## `cmp_object_is_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_map ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_map`](../document.lm2#L2456):**

```lm2
document\binary\cmp\cmp_object_is_map(input_obj)
```

**C implementation:** [cmp.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3196)

Source: [cmp.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-528) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:528 (cmp: cmp_object_is_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-528) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_6a53fb22002fd686"></a>
## `cmp_object_is_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_nil ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_nil`](../document.lm2#L2461):**

```lm2
document\binary\cmp\cmp_object_is_nil(input_obj)
```

**C implementation:** [cmp.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3148)

Source: [cmp.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-523) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:523 (cmp: cmp_object_is_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-523) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_b1f5869b26b1c635"></a>
## `cmp_object_is_short`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_short ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_short`](../document.lm2#L2466):**

```lm2
document\binary\cmp\cmp_object_is_short(input_obj)
```

**C implementation:** [cmp.c:3043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3043)

Source: [cmp.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-512) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:512 (cmp: cmp_object_is_short)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-512) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_41246de74ca34323"></a>
## `cmp_object_is_sinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_sinteger ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_sinteger`](../document.lm2#L2471):**

```lm2
document\binary\cmp\cmp_object_is_sinteger(input_obj)
```

**C implementation:** [cmp.c:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3079)

Source: [cmp.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-515) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:515 (cmp: cmp_object_is_sinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-515) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_1ac5dff37f26a81e"></a>
## `cmp_object_is_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_str ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_str`](../document.lm2#L2476):**

```lm2
document\binary\cmp\cmp_object_is_str(input_obj)
```

**C implementation:** [cmp.c:3162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3162)

Source: [cmp.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-525) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:525 (cmp: cmp_object_is_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-525) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_7bba487c44e95017"></a>
## `cmp_object_is_uchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_uchar ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_uchar`](../document.lm2#L2481):**

```lm2
document\binary\cmp\cmp_object_is_uchar(input_obj)
```

**C implementation:** [cmp.c:3083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3083)

Source: [cmp.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-516) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:516 (cmp: cmp_object_is_uchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-516) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_b0b69161659ae720"></a>
## `cmp_object_is_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_uint ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_uint`](../document.lm2#L2486):**

```lm2
document\binary\cmp\cmp_object_is_uint(input_obj)
```

**C implementation:** [cmp.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3105)

Source: [cmp.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-518) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:518 (cmp: cmp_object_is_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-518) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_a63029ee591e75fe"></a>
## `cmp_object_is_uinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_uinteger ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_uinteger`](../document.lm2#L2491):**

```lm2
document\binary\cmp\cmp_object_is_uinteger(input_obj)
```

**C implementation:** [cmp.c:3130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3130)

Source: [cmp.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-520) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:520 (cmp: cmp_object_is_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-520) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_ff0157105cb8d1d3"></a>
## `cmp_object_is_ulong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_ulong ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_ulong`](../document.lm2#L2496):**

```lm2
document\binary\cmp\cmp_object_is_ulong(input_obj)
```

**C implementation:** [cmp.c:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3117)

Source: [cmp.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-519) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:519 (cmp: cmp_object_is_ulong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-519) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_d1e4a15e0b84f446"></a>
## `cmp_object_is_ushort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_is_ushort ( const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_object_is_ushort`](../document.lm2#L2501):**

```lm2
document\binary\cmp\cmp_object_is_ushort(input_obj)
```

**C implementation:** [cmp.c:3093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3093)

Source: [cmp.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-517) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:517 (cmp: cmp_object_is_ushort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-517) · [LMX adapter: document.lm2:2400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2400)


<a id="method-capi_e546ee344773b4e7"></a>
## `cmp_object_to_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `data` | `@` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |
| `buf_size` | `uint32_t` | Capacity of data in bytes; string conversion requires room for a final zero byte. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_to_bin ( cmp_ctx_t * ctx , const cmp_object_t * obj , void * data , uint32_t buf_size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_to_bin`](../document.lm2#L1312):**

```lm2
document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
```

**C implementation:** [cmp.c:3536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3536)

Source: [cmp.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-551) · [LMX adapter: document.lm2:1300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:551 (cmp: cmp_object_to_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-551) · [LMX adapter: document.lm2:1300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1300)


<a id="method-capi_052002edec359ef7"></a>
## `cmp_object_to_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |
| `data` | `@char` | Destination storage for the MessagePack string, binary or extension payload read through ctx. † |
| `buf_size` | `uint32_t` | Capacity of data in bytes; string conversion requires room for a final zero byte. † |

**LMX result type:** `native_bool`.

```c
bool cmp_object_to_str ( cmp_ctx_t * ctx , const cmp_object_t * obj , char * data , uint32_t buf_size )
```

**Native result:** `bool`.

**Call shape [`cmp_object_to_str`](../document.lm2#L1329):**

```lm2
document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
```

**C implementation:** [cmp.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3509)

Source: [cmp.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-550) · [LMX adapter: document.lm2:1317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1317)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:550 (cmp: cmp_object_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-550) · [LMX adapter: document.lm2:1317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1317)


<a id="method-capi_22f8817c61e3d3ba"></a>
## `cmp_read_array`

Reads an array from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the element count declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_array ( cmp_ctx_t * ctx , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_array`](../document.lm2#L1764):**

```lm2
document\binary\cmp\cmp_read_array(input_ctx input_size)
```

**C implementation:** [cmp.c:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2416)

Source: [cmp.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-311) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755) · [cmp.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-312) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:312 (cmp: cmp_read_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-312) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)


<a id="method-capi_7220f2a38690864d"></a>
## `cmp_read_bin`

Reads packed binary data from the backend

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

**Native result:** `bool`.

**Call shape [`cmp_read_bin`](../document.lm2#L1204):**

```lm2
document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2396)

Source: [cmp.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-308) · [LMX adapter: document.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1192) · [cmp.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-309) · [LMX adapter: document.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:309 (cmp: cmp_read_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-309) · [LMX adapter: document.lm2:1192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1192)


<a id="method-capi_84ad69c964891e61"></a>
## `cmp_read_bin_size`

Reads the size of packed binary data from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bin_size ( cmp_ctx_t * ctx , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_bin_size`](../document.lm2#L1772):**

```lm2
document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
```

**C implementation:** [cmp.c:2378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2378)

Source: [cmp.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-305) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755) · [cmp.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-306) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:306 (cmp: cmp_read_bin_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-306) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)


<a id="method-capi_84d40b2abdd0f6e5"></a>
## `cmp_read_bool`

Reads a boolean from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `@native_bool` | Destination receiving the decoded MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bool ( cmp_ctx_t * ctx , bool * b )
```

**Native result:** `bool`.

**Call shape [`cmp_read_bool`](../document.lm2#L1705):**

```lm2
document\binary\cmp\cmp_read_bool(input_ctx input_b)
```

**C implementation:** [cmp.c:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2298)

Source: [cmp.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-287) · [LMX adapter: document.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1696) · [cmp.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-288) · [LMX adapter: document.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1696)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:288 (cmp: cmp_read_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-288) · [LMX adapter: document.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1696)


<a id="method-capi_83de7996539440de"></a>
## `cmp_read_bool_as_u8`

Reads a boolean as an unsigned char from the backend; this is useful if your application uses a different boolean type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `@uint8_t` | Destination receiving the decoded MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_bool_as_u8 ( cmp_ctx_t * ctx , uint8_t * b )
```

**Native result:** `bool`.

**Call shape [`cmp_read_bool_as_u8`](../document.lm2#L1840):**

```lm2
document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
```

**C implementation:** [cmp.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2317)

Source: [cmp.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-290) · [LMX adapter: document.lm2:1830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1830) · [cmp.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-294) · [LMX adapter: document.lm2:1830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1830)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:294 (cmp: cmp_read_bool_as_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-294) · [LMX adapter: document.lm2:1830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1830)


<a id="method-capi_10dc3be6cc15a17a"></a>
## `cmp_read_char`

Reads a signed integer that fits inside a signed char

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@int8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_char ( cmp_ctx_t * ctx , int8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_char`](../document.lm2#L1461):**

```lm2
document\binary\cmp\cmp_read_char(input_ctx input_c)
```

**C implementation:** [cmp.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1862)

Source: [cmp.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-246) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451) · [cmp.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-247) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:247 (cmp: cmp_read_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-247) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)


<a id="method-capi_cd203e526f8457d0"></a>
## `cmp_read_decimal`

Reads a floating point value (either single or double-precision) from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@double` | Destination receiving the decoded MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_decimal ( cmp_ctx_t * ctx , double * d )
```

**Native result:** `bool`.

**Call shape [`cmp_read_decimal`](../document.lm2#L1343):**

```lm2
document\binary\cmp\cmp_read_decimal(input_ctx input_d)
```

**C implementation:** [cmp.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2265)

Source: [cmp.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-276) · [LMX adapter: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1334) · [cmp.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-281) · [LMX adapter: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1334)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:281 (cmp: cmp_read_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-281) · [LMX adapter: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1334)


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

**Call shape [`cmp_read_double`](../document.lm2#L1350):**

```lm2
document\binary\cmp\cmp_read_double(input_ctx input_d)
```

**C implementation:** [cmp.c:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2249)

Source: [cmp.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-484) · [LMX adapter: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1334)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:484 (cmp: cmp_read_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-484) · [LMX adapter: document.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1334)


<a id="method-capi_8a0537806914a32c"></a>
## `cmp_read_ext`

Reads an extended type from the backend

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

**Native result:** `bool`.

**Call shape [`cmp_read_ext`](../document.lm2#L1648):**

```lm2
document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:2690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2690)

Source: [cmp.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-320) · [LMX adapter: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1634) · [cmp.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-321) · [LMX adapter: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1634)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:321 (cmp: cmp_read_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-321) · [LMX adapter: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1634)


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

**Call shape [`cmp_read_ext16`](../document.lm2#L1605):**

```lm2
document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:2627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2627)

Source: [cmp.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-501) · [LMX adapter: document.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1592)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:501 (cmp: cmp_read_ext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-501) · [LMX adapter: document.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1592)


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

**Call shape [`cmp_read_ext16_marker`](../document.lm2#L1587):**

```lm2
document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:2610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2610)

Source: [cmp.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-500) · [LMX adapter: document.lm2:1577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1577)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:500 (cmp: cmp_read_ext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-500) · [LMX adapter: document.lm2:1577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1577)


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

**Call shape [`cmp_read_ext32`](../document.lm2#L1658):**

```lm2
document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2655)

Source: [cmp.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-503) · [LMX adapter: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1634)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:503 (cmp: cmp_read_ext32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-503) · [LMX adapter: document.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1634)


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

**Call shape [`cmp_read_ext32_marker`](../document.lm2#L1620):**

```lm2
document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:2638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2638)

Source: [cmp.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-502) · [LMX adapter: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:502 (cmp: cmp_read_ext32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-502) · [LMX adapter: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610)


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

**Call shape [`cmp_read_ext8`](../document.lm2#L1691):**

```lm2
document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2599)

Source: [cmp.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-499) · [LMX adapter: document.lm2:1678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1678)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:499 (cmp: cmp_read_ext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-499) · [LMX adapter: document.lm2:1678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1678)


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

**Call shape [`cmp_read_ext8_marker`](../document.lm2#L1673):**

```lm2
document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2582)

Source: [cmp.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-498) · [LMX adapter: document.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1663)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:498 (cmp: cmp_read_ext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-498) · [LMX adapter: document.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1663)


<a id="method-capi_fef7bf9cb72772a6"></a>
## `cmp_read_ext_marker`

Reads the extended type's marker from the backend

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

**Native result:** `bool`.

**Call shape [`cmp_read_ext_marker`](../document.lm2#L1629):**

```lm2
document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2666)

Source: [cmp.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-317) · [LMX adapter: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610) · [cmp.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-318) · [LMX adapter: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:318 (cmp: cmp_read_ext_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-318) · [LMX adapter: document.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1610)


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

**Call shape [`cmp_read_fixext1`](../document.lm2#L1540):**

```lm2
document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:2467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2467)

Source: [cmp.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-488) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:488 (cmp: cmp_read_fixext1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-488) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)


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

**Call shape [`cmp_read_fixext16`](../document.lm2#L1548):**

```lm2
document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2571)

Source: [cmp.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-496) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:496 (cmp: cmp_read_fixext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-496) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)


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

**Call shape [`cmp_read_fixext16_marker`](../document.lm2#L1497):**

```lm2
document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2556)

Source: [cmp.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-495) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:495 (cmp: cmp_read_fixext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-495) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)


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

**Call shape [`cmp_read_fixext1_marker`](../document.lm2#L1504):**

```lm2
document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2452)

Source: [cmp.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-487) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:487 (cmp: cmp_read_fixext1_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-487) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)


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

**Call shape [`cmp_read_fixext2`](../document.lm2#L1556):**

```lm2
document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:2493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2493)

Source: [cmp.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-490) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:490 (cmp: cmp_read_fixext2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-490) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)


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

**Call shape [`cmp_read_fixext2_marker`](../document.lm2#L1511):**

```lm2
document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2478)

Source: [cmp.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-489) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:489 (cmp: cmp_read_fixext2_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-489) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)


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

**Call shape [`cmp_read_fixext4`](../document.lm2#L1564):**

```lm2
document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2519)

Source: [cmp.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-492) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:492 (cmp: cmp_read_fixext4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-492) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)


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

**Call shape [`cmp_read_fixext4_marker`](../document.lm2#L1518):**

```lm2
document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2504)

Source: [cmp.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-491) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:491 (cmp: cmp_read_fixext4_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-491) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)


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

**Call shape [`cmp_read_fixext8`](../document.lm2#L1572):**

```lm2
document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2545)

Source: [cmp.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-494) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:494 (cmp: cmp_read_fixext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-494) · [LMX adapter: document.lm2:1530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1530)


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

**Call shape [`cmp_read_fixext8_marker`](../document.lm2#L1525):**

```lm2
document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2530)

Source: [cmp.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-493) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:493 (cmp: cmp_read_fixext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-493) · [LMX adapter: document.lm2:1489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1489)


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

**Call shape [`cmp_read_float`](../document.lm2#L1363):**

```lm2
document\binary\cmp\cmp_read_float(input_ctx input_f)
```

**C implementation:** [cmp.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2233)

Source: [cmp.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-483) · [LMX adapter: document.lm2:1355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1355)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:483 (cmp: cmp_read_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-483) · [LMX adapter: document.lm2:1355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1355)


<a id="method-capi_3514fd0c28e1008c"></a>
## `cmp_read_int`

Reads a signed integer that fits inside a signed int

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `@int32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_int ( cmp_ctx_t * ctx , int32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_read_int`](../document.lm2#L1401):**

```lm2
document\binary\cmp\cmp_read_int(input_ctx input_i)
```

**C implementation:** [cmp.c:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1920)

Source: [cmp.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-252) · [LMX adapter: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1391) · [cmp.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-253) · [LMX adapter: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:253 (cmp: cmp_read_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-253) · [LMX adapter: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1391)


<a id="method-capi_1b54c8c3fd10a8d6"></a>
## `cmp_read_integer`

Reads a signed integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_integer ( cmp_ctx_t * ctx , int64_t * d )
```

**Native result:** `bool`.

**Call shape [`cmp_read_integer`](../document.lm2#L1424):**

```lm2
document\binary\cmp\cmp_read_integer(input_ctx input_d)
```

**C implementation:** [cmp.c:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2002)

Source: [cmp.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-258) · [LMX adapter: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1414) · [cmp.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-259) · [LMX adapter: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1414)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:259 (cmp: cmp_read_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-259) · [LMX adapter: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1414)


<a id="method-capi_66826444ede93677"></a>
## `cmp_read_long`

Reads a signed integer that fits inside a signed long

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `@int64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_long ( cmp_ctx_t * ctx , int64_t * d )
```

**Native result:** `bool`.

**Call shape [`cmp_read_long`](../document.lm2#L1433):**

```lm2
document\binary\cmp\cmp_read_long(input_ctx input_d)
```

**C implementation:** [cmp.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1958)

Source: [cmp.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-255) · [LMX adapter: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1414) · [cmp.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-256) · [LMX adapter: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1414)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:256 (cmp: cmp_read_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-256) · [LMX adapter: document.lm2:1414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1414)


<a id="method-capi_2240241f04c0eaf3"></a>
## `cmp_read_map`

Reads a map from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_map ( cmp_ctx_t * ctx , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_map`](../document.lm2#L1780):**

```lm2
document\binary\cmp\cmp_read_map(input_ctx input_size)
```

**C implementation:** [cmp.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2434)

Source: [cmp.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-314) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755) · [cmp.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-315) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:315 (cmp: cmp_read_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-315) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)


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

**Call shape [`cmp_read_nfix`](../document.lm2#L1469):**

```lm2
document\binary\cmp\cmp_read_nfix(input_ctx input_c)
```

**C implementation:** [cmp.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1770)

Source: [cmp.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-468) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:468 (cmp: cmp_read_nfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-468) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)


<a id="method-capi_3a911def11096667"></a>
## `cmp_read_nil`

"Reads" (more like "skips") a NULL value from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_nil ( cmp_ctx_t * ctx )
```

**Native result:** `bool`.

**Call shape [`cmp_read_nil`](../document.lm2#L2367):**

```lm2
document\binary\cmp\cmp_read_nil(input_ctx)
```

**C implementation:** [cmp.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2285)

Source: [cmp.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-284) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360) · [cmp.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-285) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:285 (cmp: cmp_read_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-285) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)


<a id="method-capi_a9b0ed096c10b257"></a>
## `cmp_read_object`

Reads an object from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_read_object`](../document.lm2#L1235):**

```lm2
document\binary\cmp\cmp_read_object(input_ctx input_obj)
```

**C implementation:** [cmp.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2701)

Source: [cmp.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-323) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226) · [cmp.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-324) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:324 (cmp: cmp_read_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-324) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226)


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

**Call shape [`cmp_read_pfix`](../document.lm2#L1853):**

```lm2
document\binary\cmp\cmp_read_pfix(input_ctx input_c)
```

**C implementation:** [cmp.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1755)

Source: [cmp.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-467) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:467 (cmp: cmp_read_pfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-467) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)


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

**Call shape [`cmp_read_s16`](../document.lm2#L1377):**

```lm2
document\binary\cmp\cmp_read_s16(input_ctx input_s)
```

**C implementation:** [cmp.c:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1817)

Source: [cmp.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-472) · [LMX adapter: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1368)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:472 (cmp: cmp_read_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-472) · [LMX adapter: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1368)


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

**Call shape [`cmp_read_s32`](../document.lm2#L1409):**

```lm2
document\binary\cmp\cmp_read_s32(input_ctx input_i)
```

**C implementation:** [cmp.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1832)

Source: [cmp.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-473) · [LMX adapter: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:473 (cmp: cmp_read_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-473) · [LMX adapter: document.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1391)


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

**Call shape [`cmp_read_s64`](../document.lm2#L1446):**

```lm2
document\binary\cmp\cmp_read_s64(input_ctx input_l)
```

**C implementation:** [cmp.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1847)

Source: [cmp.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-474) · [LMX adapter: document.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1437)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:474 (cmp: cmp_read_s64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-474) · [LMX adapter: document.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1437)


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

**Call shape [`cmp_read_s8`](../document.lm2#L1477):**

```lm2
document\binary\cmp\cmp_read_s8(input_ctx input_c)
```

**C implementation:** [cmp.c:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1802)

Source: [cmp.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-471) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:471 (cmp: cmp_read_s8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-471) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)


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

**Call shape [`cmp_read_sfix`](../document.lm2#L1485):**

```lm2
document\binary\cmp\cmp_read_sfix(input_ctx input_c)
```

**C implementation:** [cmp.c:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1785)

Source: [cmp.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-470) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:470 (cmp: cmp_read_sfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-470) · [LMX adapter: document.lm2:1451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1451)


<a id="method-capi_d523b9e2044b9340"></a>
## `cmp_read_short`

Reads a signed integer that fits inside a signed short

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `@int16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_short ( cmp_ctx_t * ctx , int16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_read_short`](../document.lm2#L1386):**

```lm2
document\binary\cmp\cmp_read_short(input_ctx input_s)
```

**C implementation:** [cmp.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1888)

Source: [cmp.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-249) · [LMX adapter: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1368) · [cmp.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-250) · [LMX adapter: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1368)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:250 (cmp: cmp_read_short)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-250) · [LMX adapter: document.lm2:1368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1368)


<a id="method-capi_504de11b9f9bc047"></a>
## `cmp_read_str`

Reads a string from the backend; according to the spec, the string's data ought to be encoded using UTF-8,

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

**Native result:** `bool`.

**Call shape [`cmp_read_str`](../document.lm2#L1221):**

```lm2
document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:2355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2355)

Source: [cmp.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-299) · [LMX adapter: document.lm2:1209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1209) · [cmp.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-303) · [LMX adapter: document.lm2:1209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1209)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:303 (cmp: cmp_read_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-303) · [LMX adapter: document.lm2:1209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1209)


<a id="method-capi_9bb4d90b6f6703fd"></a>
## `cmp_read_str_size`

Reads a string's size from the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `@uint32_t` | Destination receiving the payload length in bytes from the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_str_size ( cmp_ctx_t * ctx , uint32_t * size )
```

**Native result:** `bool`.

**Call shape [`cmp_read_str_size`](../document.lm2#L1788):**

```lm2
document\binary\cmp\cmp_read_str_size(input_ctx input_size)
```

**C implementation:** [cmp.c:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2336)

Source: [cmp.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-296) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755) · [cmp.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-297) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:297 (cmp: cmp_read_str_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-297) · [LMX adapter: document.lm2:1755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1755)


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

**Call shape [`cmp_read_u16`](../document.lm2#L1719):**

```lm2
document\binary\cmp\cmp_read_u16(input_ctx input_s)
```

**C implementation:** [cmp.c:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2025)

Source: [cmp.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-478) · [LMX adapter: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1710)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:478 (cmp: cmp_read_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-478) · [LMX adapter: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1710)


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

**Call shape [`cmp_read_u32`](../document.lm2#L1742):**

```lm2
document\binary\cmp\cmp_read_u32(input_ctx input_i)
```

**C implementation:** [cmp.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2040)

Source: [cmp.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-479) · [LMX adapter: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1733)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:479 (cmp: cmp_read_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-479) · [LMX adapter: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1733)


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

**Call shape [`cmp_read_u64`](../document.lm2#L1802):**

```lm2
document\binary\cmp\cmp_read_u64(input_ctx input_l)
```

**C implementation:** [cmp.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2055)

Source: [cmp.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-480) · [LMX adapter: document.lm2:1793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:480 (cmp: cmp_read_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-480) · [LMX adapter: document.lm2:1793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1793)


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

**Call shape [`cmp_read_u8`](../document.lm2#L1861):**

```lm2
document\binary\cmp\cmp_read_u8(input_ctx input_c)
```

**C implementation:** [cmp.c:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2010)

Source: [cmp.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-477) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:477 (cmp: cmp_read_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-477) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)


<a id="method-capi_92e1efb8f0fc47e9"></a>
## `cmp_read_uchar`

Reads an unsigned integer that fits inside an unsigned char

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `c` | `@uint8_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_uchar ( cmp_ctx_t * ctx , uint8_t * c )
```

**Native result:** `bool`.

**Call shape [`cmp_read_uchar`](../document.lm2#L1870):**

```lm2
document\binary\cmp\cmp_read_uchar(input_ctx input_c)
```

**C implementation:** [cmp.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2070)

Source: [cmp.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-261) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844) · [cmp.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-262) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:262 (cmp: cmp_read_uchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-262) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)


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

**Call shape [`cmp_read_ufix`](../document.lm2#L1878):**

```lm2
document\binary\cmp\cmp_read_ufix(input_ctx input_c)
```

**C implementation:** [cmp.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2006)

Source: [cmp.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-476) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:476 (cmp: cmp_read_ufix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-476) · [LMX adapter: document.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1844)


<a id="method-capi_c2464ea62f5b12dc"></a>
## `cmp_read_uint`

Reads an unsigned integer that fits inside an unsigned int

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `i` | `@uint32_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_uint ( cmp_ctx_t * ctx , uint32_t * i )
```

**Native result:** `bool`.

**Call shape [`cmp_read_uint`](../document.lm2#L1751):**

```lm2
document\binary\cmp\cmp_read_uint(input_ctx input_i)
```

**C implementation:** [cmp.c:2131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2131)

Source: [cmp.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-267) · [LMX adapter: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1733) · [cmp.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-268) · [LMX adapter: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1733)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:268 (cmp: cmp_read_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-268) · [LMX adapter: document.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1733)


<a id="method-capi_2392dc9b597689fa"></a>
## `cmp_read_uinteger`

Reads an unsigned integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_uinteger ( cmp_ctx_t * ctx , uint64_t * u )
```

**Native result:** `bool`.

**Call shape [`cmp_read_uinteger`](../document.lm2#L1816):**

```lm2
document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
```

**C implementation:** [cmp.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2228)

Source: [cmp.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-273) · [LMX adapter: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1806) · [cmp.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-274) · [LMX adapter: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:274 (cmp: cmp_read_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-274) · [LMX adapter: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1806)


<a id="method-capi_ce937626b4f2408a"></a>
## `cmp_read_ulong`

Reads an unsigned integer that fits inside an unsigned long

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `u` | `@uint64_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ulong ( cmp_ctx_t * ctx , uint64_t * u )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ulong`](../document.lm2#L1825):**

```lm2
document\binary\cmp\cmp_read_ulong(input_ctx input_u)
```

**C implementation:** [cmp.c:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2175)

Source: [cmp.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-270) · [LMX adapter: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1806) · [cmp.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-271) · [LMX adapter: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:271 (cmp: cmp_read_ulong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-271) · [LMX adapter: document.lm2:1806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1806)


<a id="method-capi_3565f87b8344c943"></a>
## `cmp_read_ushort`

Reads an unsigned integer that fits inside an unsigned short

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `s` | `@uint16_t` | Destination receiving the decoded MessagePack integer. Assigned only after the type/range check succeeds. † |

**LMX result type:** `native_bool`.

```c
bool cmp_read_ushort ( cmp_ctx_t * ctx , uint16_t * s )
```

**Native result:** `bool`.

**Call shape [`cmp_read_ushort`](../document.lm2#L1728):**

```lm2
document\binary\cmp\cmp_read_ushort(input_ctx input_s)
```

**C implementation:** [cmp.c:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2096)

Source: [cmp.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-264) · [LMX adapter: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1710) · [cmp.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-265) · [LMX adapter: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1710)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:265 (cmp: cmp_read_ushort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-265) · [LMX adapter: document.lm2:1710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1710)


<a id="method-capi_5b63fc542c28038f"></a>
## `cmp_skip_object`

Skips the next object from the backend. If that object is an array or map, this function will: - If `obj` is not `NULL`, fill in `obj` with that object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_skip_object`](../document.lm2#L1245):**

```lm2
document\binary\cmp\cmp_skip_object(input_ctx input_obj)
```

**C implementation:** [cmp.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2715)

Source: [cmp.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-326) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226) · [cmp.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-336) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:336 (cmp: cmp_skip_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-336) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226)


<a id="method-capi_493d9dc6212d2306"></a>
## `cmp_skip_object_flat`

This is similar to `cmp_skip_object`, except it tolerates flat arrays and maps. If when skipping such an array or map this function encounters another array/map, it will: - If `obj` is not `NULL`, fill in `obj` with that (nested) object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `@cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object_flat ( cmp_ctx_t * ctx , cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_skip_object_flat`](../document.lm2#L1256):**

```lm2
document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
```

<details>
<summary>Details from the library documentation</summary>

WARNING: This can cause your application to spend an unbounded amount of
time reading nested data structures.  Unless you completely trust
the data source, you should use `cmp_skip_object`.

</details>

**C implementation:** [cmp.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2773)

Source: [cmp.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-338) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226) · [cmp.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-353) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:353 (cmp: cmp_skip_object_flat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-353) · [LMX adapter: document.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1226)


<a id="method-capi_9526864fafb9fcc2"></a>
## `cmp_skip_object_limit`

WARNING: THIS FUNCTION IS DEPRECATED AND WILL BE REMOVED IN A FUTURE RELEASE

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

**Native result:** `bool`.

**Call shape [`cmp_skip_object_limit`](../document.lm2#L1272):**

```lm2
document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [cmp.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2941)

Source: [cmp.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-365) · [LMX adapter: document.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1261) · [cmp.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-386) · [LMX adapter: document.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1261)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:386 (cmp: cmp_skip_object_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-386) · [LMX adapter: document.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1261)


<a id="method-capi_0db799b62e5aa7c1"></a>
## `cmp_skip_object_no_limit`

This is similar to `cmp_skip_object`, except it will continually skip nested data structures.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_skip_object_no_limit ( cmp_ctx_t * ctx )
```

**Native result:** `bool`.

**Call shape [`cmp_skip_object_no_limit`](../document.lm2#L2374):**

```lm2
document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

WARNING: This can cause your application to spend an unbounded amount of
time reading nested data structures.  Unless you completely trust
the data source, you should use `cmp_skip_object`.

</details>

**C implementation:** [cmp.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2864)

Source: [cmp.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-355) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360) · [cmp.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-363) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:363 (cmp: cmp_skip_object_no_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-363) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)


<a id="method-capi_09dcba533d2ecf6b"></a>
## `cmp_strerror`

Returns a string description of a CMP context's error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `const: @char`.

```c
const char * cmp_strerror ( cmp_ctx_t * ctx )
```

**Native result:** `const char *`.

**Call shape [`cmp_strerror`](../document.lm2#L2356):**

```lm2
document\binary\cmp\cmp_strerror(input_ctx)
```

**C implementation:** [cmp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-807)

Source: [cmp.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-147) · [LMX adapter: document.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2349) · [cmp.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-148) · [LMX adapter: document.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:148 (cmp: cmp_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-148) · [LMX adapter: document.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2349)


<a id="method-capi_481dd9eb7c705fb6"></a>
## `cmp_version`

Returns CMP's version

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
uint32_t cmp_version ( void )
```

**Native result:** `uint32_t`.

**Call shape [`cmp_version`](../document.lm2#L2344):**

```lm2
document\binary\cmp\cmp_version()
```

**C implementation:** [cmp.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-799)

Source: [cmp.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-141) · [LMX adapter: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2332) · [cmp.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-142) · [LMX adapter: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2332)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:142 (cmp: cmp_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-142) · [LMX adapter: document.lm2:2332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2332)


<a id="method-capi_798f82f9d92ebb39"></a>
## `cmp_write_array`

Writes an array to the backend.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Number of elements declared by the MessagePack array header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_array ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_array`](../document.lm2#L1952):**

```lm2
document\binary\cmp\cmp_write_array(input_ctx input_size)
```

**C implementation:** [cmp.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1292)

Source: [cmp.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-220) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-221) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:221 (cmp: cmp_write_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-221) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

<a id="scenario-more_data_cmp_messagepack"></a>
**Write and read a MessagePack array**

Store an array containing integer -7 and string ok in MessagePack’s compact format. Three small callbacks connect cmp to an ordinary C file stream.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/archives_cmp.lm2"

CmpMessagepack:
    return: int
    run:
        @Standard\File: file := Standard\tmpfile()
        document\binary\cmp\cmp_ctx_t: writer
        document\binary\cmp\cmp_ctx_t: reader
        uint32_t: count := 0
        uint32_t: capacity := 8
        int32_t: number := 0
        [8]char: text
        Standard\assert(file != 0)
        document\binary\cmp_init(@writer, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
        Standard\assert(document\binary\cmp_write_array(@writer, 2))
        Standard\assert(document\binary\cmp_write_integer(@writer, -7))
        Standard\assert(document\binary\cmp_write_str(@writer, "ok", 2))
        Standard\rewind(file)
        document\binary\cmp_init(@reader, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
        Standard\assert(document\binary\cmp_read_array(@reader, @count) && count = 2)
        Standard\assert(document\binary\cmp_read_int(@reader, @number) && number = -7)
        Standard\assert(document\binary\cmp_read_str(@reader, @text[0], @capacity) && capacity = 2 && Standard\strcmp(@text[0], "ok") = 0)
        Standard\assert(Standard\fclose(file) = 0)
        Standard\puts("MessagePack: [-7, ok]")
        return: 0
```

Reading back checks the array length, integer and string. The string read accepts buffer capacity and replaces it with the actual length excluding the terminating zero.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.lm3&lang=en&ref=main#line-1)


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

**Call shape [`cmp_write_array16`](../document.lm2#L1903):**

```lm2
document\binary\cmp\cmp_write_array16(input_ctx input_size)
```

**C implementation:** [cmp.c:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1266)

Source: [cmp.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-439) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:439 (cmp: cmp_write_array16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-439) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)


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

**Call shape [`cmp_write_array32`](../document.lm2#L1959):**

```lm2
document\binary\cmp\cmp_write_array32(input_ctx input_size)
```

**C implementation:** [cmp.c:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1279)

Source: [cmp.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-440) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:440 (cmp: cmp_write_array32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-440) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


<a id="method-capi_f7319ee4b9eb8076"></a>
## `cmp_write_bin`

Writes binary data to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin`](../document.lm2#L805):**

```lm2
document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1249)

Source: [cmp.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-211) · [LMX adapter: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793) · [cmp.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-212) · [LMX adapter: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:212 (cmp: cmp_write_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-212) · [LMX adapter: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)


<a id="method-capi_cd257871b9acd186"></a>
## `cmp_write_bin16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin16 ( cmp_ctx_t * ctx , const void * data , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin16`](../document.lm2#L788):**

```lm2
document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1199)

Source: [cmp.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-434) · [LMX adapter: document.lm2:777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:434 (cmp: cmp_write_bin16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-434) · [LMX adapter: document.lm2:777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-777)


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

**Call shape [`cmp_write_bin16_marker`](../document.lm2#L1911):**

```lm2
document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1186)

Source: [cmp.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-433) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:433 (cmp: cmp_write_bin16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-433) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)


<a id="method-capi_cab43d4d75b94f6b"></a>
## `cmp_write_bin32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin32 ( cmp_ctx_t * ctx , const void * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin32`](../document.lm2#L814):**

```lm2
document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1226)

Source: [cmp.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-436) · [LMX adapter: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:436 (cmp: cmp_write_bin32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-436) · [LMX adapter: document.lm2:793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-793)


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

**Call shape [`cmp_write_bin32_marker`](../document.lm2#L1967):**

```lm2
document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1213)

Source: [cmp.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-435) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:435 (cmp: cmp_write_bin32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-435) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


<a id="method-capi_ddb1239a2dd62fc1"></a>
## `cmp_write_bin8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin8 ( cmp_ctx_t * ctx , const void * data , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin8`](../document.lm2#L830):**

```lm2
document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1172)

Source: [cmp.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-432) · [LMX adapter: document.lm2:819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-819)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:432 (cmp: cmp_write_bin8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-432) · [LMX adapter: document.lm2:819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-819)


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

**Call shape [`cmp_write_bin8_marker`](../document.lm2#L2101):**

```lm2
document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1161)

Source: [cmp.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-431) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:431 (cmp: cmp_write_bin8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-431) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)


<a id="method-capi_47d19190a37e840b"></a>
## `cmp_write_bin_marker`

Writes the binary data marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bin_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bin_marker`](../document.lm2#L1977):**

```lm2
document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1240)

Source: [cmp.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-214) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-218) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:218 (cmp: cmp_write_bin_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-218) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


<a id="method-capi_b784a2e284b05fc3"></a>
## `cmp_write_bool`

Writes a boolean value to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `native_bool` | Value to encode as a MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_bool ( cmp_ctx_t * ctx , bool b )
```

**Native result:** `bool`.

**Call shape [`cmp_write_bool`](../document.lm2#L1168):**

```lm2
document\binary\cmp\cmp_write_bool(input_ctx input_b)
```

<a id="worked-capi_b784a2e284b05fc3"></a>
**LMX example · `cmp_write_bool`**

Record the answer from `cmp_write_bool` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_bool(ctx b)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [cmp.c:1006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1006)

Source: [cmp.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-173) · [LMX adapter: document.lm2:1159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1159) · [cmp.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-174) · [LMX adapter: document.lm2:1159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:174 (cmp: cmp_write_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-174) · [LMX adapter: document.lm2:1159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1159)


<a id="method-capi_28824b8a4487b1d1"></a>
## `cmp_write_decimal`

Writes a floating-point value (either single or double-precision) to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `double` | Value to encode as a MessagePack floating-point number. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_decimal ( cmp_ctx_t * ctx , double d )
```

**Native result:** `bool`.

**Call shape [`cmp_write_decimal`](../document.lm2#L844):**

```lm2
document\binary\cmp\cmp_write_decimal(input_ctx input_d)
```

**C implementation:** [cmp.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-983)

Source: [cmp.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-156) · [LMX adapter: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835) · [cmp.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-161) · [LMX adapter: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:161 (cmp: cmp_write_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-161) · [LMX adapter: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)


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

**Call shape [`cmp_write_double`](../document.lm2#L851):**

```lm2
document\binary\cmp\cmp_write_double(input_ctx input_d)
```

**C implementation:** [cmp.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-964)

Source: [cmp.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-419) · [LMX adapter: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:419 (cmp: cmp_write_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-419) · [LMX adapter: document.lm2:835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-835)


<a id="method-capi_3831e1bf4c984107"></a>
## `cmp_write_ext`

Writes an extended type to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext`](../document.lm2#L1110):**

```lm2
document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:1558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1558)

Source: [cmp.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-226) · [LMX adapter: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096) · [cmp.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-227) · [LMX adapter: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:227 (cmp: cmp_write_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-227) · [LMX adapter: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)


<a id="method-capi_7e9e698e49a5f143"></a>
## `cmp_write_ext16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext16 ( cmp_ctx_t * ctx , int8_t type , uint16_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext16`](../document.lm2#L1064):**

```lm2
document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1499)

Source: [cmp.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-461) · [LMX adapter: document.lm2:1051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1051)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:461 (cmp: cmp_write_ext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-461) · [LMX adapter: document.lm2:1051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1051)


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

**Call shape [`cmp_write_ext16_marker`](../document.lm2#L1046):**

```lm2
document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1481)

Source: [cmp.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-460) · [LMX adapter: document.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1035)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:460 (cmp: cmp_write_ext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-460) · [LMX adapter: document.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1035)


<a id="method-capi_616527daebee7c3d"></a>
## `cmp_write_ext32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext32 ( cmp_ctx_t * ctx , int8_t type , uint32_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext32`](../document.lm2#L1120):**

```lm2
document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1528)

Source: [cmp.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-464) · [LMX adapter: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:464 (cmp: cmp_write_ext32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-464) · [LMX adapter: document.lm2:1096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1096)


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

**Call shape [`cmp_write_ext32_marker`](../document.lm2#L1080):**

```lm2
document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1510)

Source: [cmp.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-463) · [LMX adapter: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:463 (cmp: cmp_write_ext32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-463) · [LMX adapter: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)


<a id="method-capi_6bae142263d72eed"></a>
## `cmp_write_ext8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_ext8 ( cmp_ctx_t * ctx , int8_t type , uint8_t size , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_ext8`](../document.lm2#L1154):**

```lm2
document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
```

**C implementation:** [cmp.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1470)

Source: [cmp.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-458) · [LMX adapter: document.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1141)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:458 (cmp: cmp_write_ext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-458) · [LMX adapter: document.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1141)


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

**Call shape [`cmp_write_ext8_marker`](../document.lm2#L1136):**

```lm2
document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1454)

Source: [cmp.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-457) · [LMX adapter: document.lm2:1125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1125)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:457 (cmp: cmp_write_ext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-457) · [LMX adapter: document.lm2:1125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1125)


<a id="method-capi_abf4f14fe8d5eb9b"></a>
## `cmp_write_ext_marker`

Writes the extended type marker to the backend. This is useful if you want to write the type's data in chunks instead of a single shot.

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

**Native result:** `bool`.

**Call shape [`cmp_write_ext_marker`](../document.lm2#L1091):**

```lm2
document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
```

**C implementation:** [cmp.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1539)

Source: [cmp.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-230) · [LMX adapter: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069) · [cmp.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-234) · [LMX adapter: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:234 (cmp: cmp_write_ext_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-234) · [LMX adapter: document.lm2:1069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1069)


<a id="method-capi_a983a6e7bdc377da"></a>
## `cmp_write_false`

Writes false to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_false ( cmp_ctx_t * ctx )
```

**Native result:** `bool`.

**Call shape [`cmp_write_false`](../document.lm2#L2381):**

```lm2
document\binary\cmp\cmp_write_false(input_ctx)
```

**C implementation:** [cmp.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1002)

Source: [cmp.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-170) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360) · [cmp.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-171) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:171 (cmp: cmp_write_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-171) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)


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

**Call shape [`cmp_write_fixarray`](../document.lm2#L2108):**

```lm2
document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
```

**C implementation:** [cmp.c:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1258)

Source: [cmp.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-438) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:438 (cmp: cmp_write_fixarray)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-438) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)


<a id="method-capi_8a2bfaef832b60d8"></a>
## `cmp_write_fixext1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext1 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext1`](../document.lm2#L998):**

```lm2
document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1355)

Source: [cmp.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-447) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:447 (cmp: cmp_write_fixext1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-447) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)


<a id="method-capi_b1b62887f7b19663"></a>
## `cmp_write_fixext16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext16 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext16`](../document.lm2#L1006):**

```lm2
document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1443)

Source: [cmp.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-455) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:455 (cmp: cmp_write_fixext16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-455) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)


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

**Call shape [`cmp_write_fixext16_marker`](../document.lm2#L955):**

```lm2
document\binary\cmp\cmp_write_fixext16_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1432)

Source: [cmp.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-454) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:454 (cmp: cmp_write_fixext16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-454) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)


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

**Call shape [`cmp_write_fixext1_marker`](../document.lm2#L962):**

```lm2
document\binary\cmp\cmp_write_fixext1_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1344)

Source: [cmp.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-446) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:446 (cmp: cmp_write_fixext1_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-446) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)


<a id="method-capi_2a800ce247d9cbdc"></a>
## `cmp_write_fixext2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext2 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext2`](../document.lm2#L1014):**

```lm2
document\binary\cmp\cmp_write_fixext2(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1377)

Source: [cmp.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-449) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:449 (cmp: cmp_write_fixext2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-449) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)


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

**Call shape [`cmp_write_fixext2_marker`](../document.lm2#L969):**

```lm2
document\binary\cmp\cmp_write_fixext2_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1366)

Source: [cmp.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-448) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:448 (cmp: cmp_write_fixext2_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-448) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)


<a id="method-capi_bbaa73d8af176a04"></a>
## `cmp_write_fixext4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext4 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext4`](../document.lm2#L1022):**

```lm2
document\binary\cmp\cmp_write_fixext4(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1399)

Source: [cmp.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-451) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:451 (cmp: cmp_write_fixext4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-451) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)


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

**Call shape [`cmp_write_fixext4_marker`](../document.lm2#L976):**

```lm2
document\binary\cmp\cmp_write_fixext4_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1388)

Source: [cmp.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-450) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:450 (cmp: cmp_write_fixext4_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-450) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)


<a id="method-capi_d4609ac2e34c47af"></a>
## `cmp_write_fixext8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `type` | `int8_t` | Signed MessagePack extension type tag written to the extension header. † |
| `data` | `const: @` | Payload bytes to serialize after the MessagePack header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_fixext8 ( cmp_ctx_t * ctx , int8_t type , const void * data )
```

**Native result:** `bool`.

**Call shape [`cmp_write_fixext8`](../document.lm2#L1030):**

```lm2
document\binary\cmp\cmp_write_fixext8(input_ctx input_type input_data)
```

**C implementation:** [cmp.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1421)

Source: [cmp.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-453) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:453 (cmp: cmp_write_fixext8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-453) · [LMX adapter: document.lm2:988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-988)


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

**Call shape [`cmp_write_fixext8_marker`](../document.lm2#L983):**

```lm2
document\binary\cmp\cmp_write_fixext8_marker(input_ctx input_type)
```

**C implementation:** [cmp.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1410)

Source: [cmp.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-452) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:452 (cmp: cmp_write_fixext8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-452) · [LMX adapter: document.lm2:947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-947)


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

**Call shape [`cmp_write_fixmap`](../document.lm2#L2115):**

```lm2
document\binary\cmp\cmp_write_fixmap(input_ctx input_size)
```

**C implementation:** [cmp.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1301)

Source: [cmp.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-442) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:442 (cmp: cmp_write_fixmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-442) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)


<a id="method-capi_4d65966295a18e77"></a>
## `cmp_write_fixstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @char` | Payload bytes to serialize after the MessagePack header. † |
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

**C implementation:** [cmp.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1028)

Source: [cmp.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-423) · [LMX adapter: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-752)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:423 (cmp: cmp_write_fixstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-423) · [LMX adapter: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-752)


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

**Call shape [`cmp_write_fixstr_marker`](../document.lm2#L2123):**

```lm2
document\binary\cmp\cmp_write_fixstr_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1020)

Source: [cmp.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-422) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:422 (cmp: cmp_write_fixstr_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-422) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)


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

**Call shape [`cmp_write_float`](../document.lm2#L864):**

```lm2
document\binary\cmp\cmp_write_float(input_ctx input_f)
```

**C implementation:** [cmp.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-941)

Source: [cmp.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-418) · [LMX adapter: document.lm2:856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-856)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:418 (cmp: cmp_write_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-418) · [LMX adapter: document.lm2:856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-856)


<a id="method-capi_c92bc0c0b3b53402"></a>
## `cmp_write_integer`

Writes a signed integer to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `d` | `int64_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_integer ( cmp_ctx_t * ctx , int64_t d )
```

**Native result:** `bool`.

**Call shape [`cmp_write_integer`](../document.lm2#L904):**

```lm2
document\binary\cmp\cmp_write_integer(input_ctx input_d)
```

<a id="worked-capi_c92bc0c0b3b53402"></a>
**LMX example · `cmp_write_integer`**

Record the answer from `cmp_write_integer` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_integer(ctx d)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [cmp.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-874)

Source: [cmp.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-150) · [LMX adapter: document.lm2:895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-895) · [cmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-151) · [LMX adapter: document.lm2:895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:151 (cmp: cmp_write_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-151) · [LMX adapter: document.lm2:895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-895)


<a id="method-capi_587d1535266d2638"></a>
## `cmp_write_map`

Writes a map to the backend.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Number of key/value pairs declared by the MessagePack map header. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_map ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_map`](../document.lm2#L1985):**

```lm2
document\binary\cmp\cmp_write_map(input_ctx input_size)
```

<a id="worked-capi_587d1535266d2638"></a>
**LMX example · `cmp_write_map`**

Record the answer from `cmp_write_map` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_map(ctx size)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [cmp.c:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1335)

Source: [cmp.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-223) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-224) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:224 (cmp: cmp_write_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-224) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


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

**Call shape [`cmp_write_map16`](../document.lm2#L1918):**

```lm2
document\binary\cmp\cmp_write_map16(input_ctx input_size)
```

**C implementation:** [cmp.c:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1309)

Source: [cmp.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-443) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:443 (cmp: cmp_write_map16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-443) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)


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

**Call shape [`cmp_write_map32`](../document.lm2#L1992):**

```lm2
document\binary\cmp\cmp_write_map32(input_ctx input_size)
```

**C implementation:** [cmp.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1322)

Source: [cmp.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-444) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:444 (cmp: cmp_write_map32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-444) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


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

**Call shape [`cmp_write_nfix`](../document.lm2#L929):**

```lm2
document\binary\cmp\cmp_write_nfix(input_ctx input_c)
```

**C implementation:** [cmp.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-822)

Source: [cmp.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-403) · [LMX adapter: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-921)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:403 (cmp: cmp_write_nfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-403) · [LMX adapter: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-921)


<a id="method-capi_8a6b8dfd0594c33f"></a>
## `cmp_write_nil`

Writes NULL to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_nil ( cmp_ctx_t * ctx )
```

**Native result:** `bool`.

**Call shape [`cmp_write_nil`](../document.lm2#L2388):**

```lm2
document\binary\cmp\cmp_write_nil(input_ctx)
```

<a id="worked-capi_8a6b8dfd0594c33f"></a>
**LMX example · `cmp_write_nil`**

Record the answer from `cmp_write_nil` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\cmp\cmp_write_nil(ctx)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [cmp.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-994)

Source: [cmp.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-164) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360) · [cmp.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-165) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:165 (cmp: cmp_write_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-165) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)


<a id="method-capi_d9ddecef8467c90d"></a>
## `cmp_write_object`

Writes an object to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_object ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_write_object`](../document.lm2#L1286):**

```lm2
document\binary\cmp\cmp_write_object(input_ctx input_obj)
```

**C implementation:** [cmp.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1577)

Source: [cmp.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-236) · [LMX adapter: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1277) · [cmp.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-237) · [LMX adapter: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1277)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:237 (cmp: cmp_write_object)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-237) · [LMX adapter: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1277)


<a id="method-capi_48b11c380099c404"></a>
## `cmp_write_object_v4`

Writes an object to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `obj` | `const: @cmp_object_t` | Decoded MessagePack object carrying its type and scalar value or container length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_object_v4 ( cmp_ctx_t * ctx , const cmp_object_t * obj )
```

**Native result:** `bool`.

**Call shape [`cmp_write_object_v4`](../document.lm2#L1295):**

```lm2
document\binary\cmp\cmp_write_object_v4(input_ctx input_obj)
```

**C implementation:** [cmp.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1671)

Source: [cmp.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-239) · [LMX adapter: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1277) · [cmp.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-244) · [LMX adapter: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1277)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:244 (cmp: cmp_write_object_v4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-244) · [LMX adapter: document.lm2:1277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1277)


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

**Call shape [`cmp_write_pfix`](../document.lm2#L2074):**

```lm2
document\binary\cmp\cmp_write_pfix(input_ctx input_c)
```

**C implementation:** [cmp.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-814)

Source: [cmp.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-402) · [LMX adapter: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2066)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:402 (cmp: cmp_write_pfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-402) · [LMX adapter: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2066)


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

**Call shape [`cmp_write_s16`](../document.lm2#L877):**

```lm2
document\binary\cmp\cmp_write_s16(input_ctx input_s)
```

**C implementation:** [cmp.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-847)

Source: [cmp.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-407) · [LMX adapter: document.lm2:869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-869)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:407 (cmp: cmp_write_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-407) · [LMX adapter: document.lm2:869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-869)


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

**Call shape [`cmp_write_s32`](../document.lm2#L890):**

```lm2
document\binary\cmp\cmp_write_s32(input_ctx input_i)
```

**C implementation:** [cmp.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-856)

Source: [cmp.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-408) · [LMX adapter: document.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-882)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:408 (cmp: cmp_write_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-408) · [LMX adapter: document.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-882)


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

**Call shape [`cmp_write_s64`](../document.lm2#L916):**

```lm2
document\binary\cmp\cmp_write_s64(input_ctx input_l)
```

**C implementation:** [cmp.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-865)

Source: [cmp.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-409) · [LMX adapter: document.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-908)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:409 (cmp: cmp_write_s64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-409) · [LMX adapter: document.lm2:908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-908)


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

**Call shape [`cmp_write_s8`](../document.lm2#L936):**

```lm2
document\binary\cmp\cmp_write_s8(input_ctx input_c)
```

**C implementation:** [cmp.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-840)

Source: [cmp.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-406) · [LMX adapter: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-921)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:406 (cmp: cmp_write_s8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-406) · [LMX adapter: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-921)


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

**Call shape [`cmp_write_sfix`](../document.lm2#L943):**

```lm2
document\binary\cmp\cmp_write_sfix(input_ctx input_c)
```

**C implementation:** [cmp.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-830)

Source: [cmp.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-405) · [LMX adapter: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-921)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:405 (cmp: cmp_write_sfix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-405) · [LMX adapter: document.lm2:921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-921)


<a id="method-capi_d98cbbd83f8b4c6f"></a>
## `cmp_write_str`

Writes a string to the backend; according to the MessagePack spec, this must be encoded using UTF-8, but CMP leaves that job up to the programmer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @char` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str`](../document.lm2#L726):**

```lm2
document\binary\cmp\cmp_write_str(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1141)

Source: [cmp.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-182) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713) · [cmp.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-186) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:186 (cmp: cmp_write_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-186) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713)


<a id="method-capi_82f40d3ba4b38e2a"></a>
## `cmp_write_str16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @char` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint16_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str16 ( cmp_ctx_t * ctx , const char * data , uint16_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str16`](../document.lm2#L708):**

```lm2
document\binary\cmp\cmp_write_str16(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1080)

Source: [cmp.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-427) · [LMX adapter: document.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-697)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:427 (cmp: cmp_write_str16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-427) · [LMX adapter: document.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-697)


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

**Call shape [`cmp_write_str16_marker`](../document.lm2#L1926):**

```lm2
document\binary\cmp\cmp_write_str16_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1067)

Source: [cmp.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-426) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:426 (cmp: cmp_write_str16_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-426) · [LMX adapter: document.lm2:1895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1895)


<a id="method-capi_3313000eb1c39f14"></a>
## `cmp_write_str32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @char` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str32 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str32`](../document.lm2#L735):**

```lm2
document\binary\cmp\cmp_write_str32(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1107)

Source: [cmp.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-429) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:429 (cmp: cmp_write_str32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-429) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713)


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

**Call shape [`cmp_write_str32_marker`](../document.lm2#L2000):**

```lm2
document\binary\cmp\cmp_write_str32_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1094)

Source: [cmp.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-428) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:428 (cmp: cmp_write_str32_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-428) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


<a id="method-capi_c63e11c28651fd46"></a>
## `cmp_write_str8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @char` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint8_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str8 ( cmp_ctx_t * ctx , const char * data , uint8_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str8`](../document.lm2#L772):**

```lm2
document\binary\cmp\cmp_write_str8(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1053)

Source: [cmp.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-425) · [LMX adapter: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-752)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:425 (cmp: cmp_write_str8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-425) · [LMX adapter: document.lm2:752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-752)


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

**Call shape [`cmp_write_str8_marker`](../document.lm2#L2131):**

```lm2
document\binary\cmp\cmp_write_str8_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1042)

Source: [cmp.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-424) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:424 (cmp: cmp_write_str8_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-424) · [LMX adapter: document.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2092)


<a id="method-capi_43010949c1792447"></a>
## `cmp_write_str_marker`

Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str_marker ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str_marker`](../document.lm2#L2010):**

```lm2
document\binary\cmp\cmp_write_str_marker(input_ctx input_size)
```

**C implementation:** [cmp.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1121)

Source: [cmp.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-196) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-200) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:200 (cmp: cmp_write_str_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-200) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


<a id="method-capi_1eeba44b5b193d99"></a>
## `cmp_write_str_marker_v4`

Writes the string marker to the backend. This is useful if you are writing data in chunks instead of a single shot. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str_marker_v4 ( cmp_ctx_t * ctx , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str_marker_v4`](../document.lm2#L2021):**

```lm2
document\binary\cmp\cmp_write_str_marker_v4(input_ctx input_size)
```

**C implementation:** [cmp.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1132)

Source: [cmp.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-202) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943) · [cmp.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-209) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:209 (cmp: cmp_write_str_marker_v4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-209) · [LMX adapter: document.lm2:1943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1943)


<a id="method-capi_49aca786596f7d3c"></a>
## `cmp_write_str_v4`

Writes a string to the backend. This avoids using the STR8 marker, which is unsupported by MessagePack v4, the version implemented by many other MessagePack libraries. No encoding is assumed in this case, not that it matters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `data` | `const: @char` | Payload bytes to serialize after the MessagePack header. † |
| `size` | `uint32_t` | Payload length in bytes recorded in the MessagePack header; a string terminator is not part of that length. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_str_v4 ( cmp_ctx_t * ctx , const char * data , uint32_t size )
```

**Native result:** `bool`.

**Call shape [`cmp_write_str_v4`](../document.lm2#L747):**

```lm2
document\binary\cmp\cmp_write_str_v4(input_ctx input_data input_size)
```

**C implementation:** [cmp.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1152)

Source: [cmp.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-188) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713) · [cmp.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-194) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:194 (cmp: cmp_write_str_v4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-194) · [LMX adapter: document.lm2:713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-713)


<a id="method-capi_b8a09e70b3398efd"></a>
## `cmp_write_true`

Writes true to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_true ( cmp_ctx_t * ctx )
```

**Native result:** `bool`.

**Call shape [`cmp_write_true`](../document.lm2#L2395):**

```lm2
document\binary\cmp\cmp_write_true(input_ctx)
```

**C implementation:** [cmp.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-998)

Source: [cmp.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-167) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360) · [cmp.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-168) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:168 (cmp: cmp_write_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-168) · [LMX adapter: document.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2360)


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

**Call shape [`cmp_write_u16`](../document.lm2#L1891):**

```lm2
document\binary\cmp\cmp_write_u16(input_ctx input_s)
```

**C implementation:** [cmp.c:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-900)

Source: [cmp.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-413) · [LMX adapter: document.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1883)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:413 (cmp: cmp_write_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-413) · [LMX adapter: document.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1883)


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

**Call shape [`cmp_write_u32`](../document.lm2#L1939):**

```lm2
document\binary\cmp\cmp_write_u32(input_ctx input_i)
```

**C implementation:** [cmp.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-909)

Source: [cmp.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-414) · [LMX adapter: document.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:414 (cmp: cmp_write_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-414) · [LMX adapter: document.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1931)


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

**Call shape [`cmp_write_u64`](../document.lm2#L2034):**

```lm2
document\binary\cmp\cmp_write_u64(input_ctx input_l)
```

**C implementation:** [cmp.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-918)

Source: [cmp.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-415) · [LMX adapter: document.lm2:2026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2026)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:415 (cmp: cmp_write_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-415) · [LMX adapter: document.lm2:2026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2026)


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

**Call shape [`cmp_write_u8`](../document.lm2#L2081):**

```lm2
document\binary\cmp\cmp_write_u8(input_ctx input_c)
```

**C implementation:** [cmp.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-893)

Source: [cmp.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-412) · [LMX adapter: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2066)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:412 (cmp: cmp_write_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-412) · [LMX adapter: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2066)


<a id="method-capi_ddda511c45fb181c"></a>
## `cmp_write_u8_as_bool`

Writes an unsigned char's value to the backend as a boolean. This is useful if you are using a different boolean type in your application.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `b` | `uint8_t` | Value to encode as a MessagePack Boolean value. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_u8_as_bool ( cmp_ctx_t * ctx , uint8_t b )
```

**Native result:** `bool`.

**Call shape [`cmp_write_u8_as_bool`](../document.lm2#L2062):**

```lm2
document\binary\cmp\cmp_write_u8_as_bool(input_ctx input_b)
```

**C implementation:** [cmp.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-1013)

Source: [cmp.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-176) · [LMX adapter: document.lm2:2052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2052) · [cmp.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-180) · [LMX adapter: document.lm2:2052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2052)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:180 (cmp: cmp_write_u8_as_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-180) · [LMX adapter: document.lm2:2052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2052)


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

**Call shape [`cmp_write_ufix`](../document.lm2#L2088):**

```lm2
document\binary\cmp\cmp_write_ufix(input_ctx input_c)
```

**C implementation:** [cmp.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-889)

Source: [cmp.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-411) · [LMX adapter: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2066)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:411 (cmp: cmp_write_ufix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-411) · [LMX adapter: document.lm2:2066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2066)


<a id="method-capi_5ad8b72c153de5cf"></a>
## `cmp_write_uinteger`

Writes an unsigned integer to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@cmp_ctx_t` | MessagePack I/O context connecting the decoder or encoder to its reader, writer and user data. † |
| `u` | `uint64_t` | Value to encode as a MessagePack integer. Its value is serialized by the context writer. † |

**LMX result type:** `native_bool`.

```c
bool cmp_write_uinteger ( cmp_ctx_t * ctx , uint64_t u )
```

**Native result:** `bool`.

**Call shape [`cmp_write_uinteger`](../document.lm2#L2047):**

```lm2
document\binary\cmp\cmp_write_uinteger(input_ctx input_u)
```

**C implementation:** [cmp.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-927)

Source: [cmp.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-153) · [LMX adapter: document.lm2:2038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2038) · [cmp.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-154) · [LMX adapter: document.lm2:2038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2038)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:154 (cmp: cmp_write_uinteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-154) · [LMX adapter: document.lm2:2038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2038)
