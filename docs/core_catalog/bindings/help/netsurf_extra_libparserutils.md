# netsurf_extra:libparserutils — method reference

Pinned source version: `0.2.5`. License: MIT.

<a id="example"></a>
## LMX example · `parserutils_charset_mibenum_from_name`

Resolve the name `UTF-8` to a numeric character set identifier. Pass the five bytes of the name.

```lm2
CharsetNumber:
    const: @char: alias
    return: uint16_t
    run:
        size_t: length := 5
        return: text\unicode\libparserutils\parserutils_charset_mibenum_from_name(alias length)
```

The character set registry assigns 106 to UTF-8. Programs can compare identifiers across spelling variants.

[`parserutils_charset_mibenum_from_name`](#method-capi_3cad491b1a01facf)

## Practical examples

- [Convert a UTF-8 code point](#scenario-more_data_parserutils_utf8)

## Function examples

[`parserutils_charset_mibenum_to_name`](#worked-capi_6840abf2d887854c) · [`parserutils_vector_get_length`](#worked-capi_8c0aae38811a975b) · [`parserutils_vector_iterate`](#worked-capi_0682add936719ca5)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_d21de8e81c08d6f6"></a>
## `parserutils_buffer_append`

Append data to a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to append to |
| `data` | `const: @uint8_t` | The data to append |
| `len` | `size_t` | The length, in bytes, of the data to append |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_append ( parserutils_buffer * buffer , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_buffer_append`](../text.lm2#L10253):**

```lm2
text\unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
```

**C implementation:** [buffer.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-120)

Source: [buffer.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-112) · [buffer.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-31) · [LMX adapter: text.lm2:10242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10242)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:31 (libparserutils: parserutils_buffer_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-31) · [LMX adapter: text.lm2:10242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10242)


<a id="method-capi_1e156a884096905a"></a>
## `parserutils_buffer_appendv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to append to |
| `count` | `size_t` | The number of data blocks to append |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_appendv ( parserutils_buffer * buffer , size_t count , ... )
```

**Native result:** `parserutils_error`.

**Call form `parserutils_buffer_appendv`:** variadic arguments require a finite typed specialization

**C implementation:** [buffer.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-144)

Source: [buffer.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-33) · [LMX description: netsurf_extra_libparserutils.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libparserutils.lmx&lang=en#line-46) · [buffer.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-139) · [buffer.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-140)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:33 (libparserutils: parserutils_buffer_appendv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-33) · [LMX description: netsurf_extra_libparserutils.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libparserutils.lmx&lang=en#line-46)


<a id="method-capi_a69a57eb940bae13"></a>
## `parserutils_buffer_create`

Create a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@@parserutils_buffer` | Pointer to location to receive memory buffer |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_create ( parserutils_buffer * * buffer )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on bad parameters,
PARSERUTILS_NOMEM on memory exhausion

**Call shape [`parserutils_buffer_create`](../text.lm2#L10782):**

```lm2
text\unicode\libparserutils\parserutils_buffer_create(input_buffer)
```

**C implementation:** [buffer.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-23)

Source: [buffer.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-15) · [buffer.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-28) · [LMX adapter: text.lm2:10775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10775)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:28 (libparserutils: parserutils_buffer_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-28) · [LMX adapter: text.lm2:10775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10775)


<a id="method-capi_b619cbe29f2671f5"></a>
## `parserutils_buffer_destroy`

Destroy a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to destroy |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_destroy ( parserutils_buffer * buffer )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_buffer_destroy`](../text.lm2#L10677):**

```lm2
text\unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
```

**C implementation:** [buffer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-55)

Source: [buffer.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-49) · [buffer.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-29) · [LMX adapter: text.lm2:10670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10670)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:29 (libparserutils: parserutils_buffer_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-29) · [LMX adapter: text.lm2:10670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10670)


<a id="method-capi_10d0a5d1797e2861"></a>
## `parserutils_buffer_discard`

Discard a section of a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to discard data from |
| `offset` | `size_t` | The offset into the buffer of the start of the section |
| `len` | `size_t` | The number of bytes to discard |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_discard ( parserutils_buffer * buffer , size_t offset , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_buffer_discard`](../text.lm2#L10287):**

```lm2
text\unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
```

**C implementation:** [buffer.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-208)

Source: [buffer.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-200) · [buffer.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-37) · [LMX adapter: text.lm2:10276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10276)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:37 (libparserutils: parserutils_buffer_discard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-37) · [LMX adapter: text.lm2:10276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10276)


<a id="method-capi_cb8a4a9f70641602"></a>
## `parserutils_buffer_grow`

Extend the amount of space allocated for a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to extend |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_grow ( parserutils_buffer * buffer )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_buffer_grow`](../text.lm2#L10684):**

```lm2
text\unicode\libparserutils\parserutils_buffer_grow(input_buffer)
```

**C implementation:** [buffer.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-235)

Source: [buffer.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-229) · [buffer.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-40) · [LMX adapter: text.lm2:10670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10670)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:40 (libparserutils: parserutils_buffer_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-40) · [LMX adapter: text.lm2:10670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10670)


<a id="method-capi_acf24a41f17c67d9"></a>
## `parserutils_buffer_insert`

Insert data into a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to insert into |
| `offset` | `size_t` | The offset into the buffer to insert at |
| `data` | `const: @uint8_t` | The data to insert |
| `len` | `size_t` | The length, in bytes, of the data to insert |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_insert ( parserutils_buffer * buffer , size_t offset , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_buffer_insert`](../text.lm2#L10271):**

```lm2
text\unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
```

**C implementation:** [buffer.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-175)

Source: [buffer.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-166) · [buffer.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-35) · [LMX adapter: text.lm2:10258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10258)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:35 (libparserutils: parserutils_buffer_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-35) · [LMX adapter: text.lm2:10258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10258)


<a id="method-capi_93d408d1105e17fa"></a>
## `parserutils_buffer_randomise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | Resizable buffer whose storage is relocated in debug builds while its contents are preserved, to expose stale-pointer assumptions. † |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_randomise ( parserutils_buffer * buffer )
```

**Native result:** `parserutils_error`.

**Call shape [`parserutils_buffer_randomise`](../text.lm2#L10690):**

```lm2
text\unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
```

**C implementation:** [buffer.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-249)

Source: [buffer.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-42) · [LMX adapter: text.lm2:10670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10670)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: buffer.h:42 (libparserutils: parserutils_buffer_randomise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=en#line-42) · [LMX adapter: text.lm2:10670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10670)


<a id="method-capi_04c781057d8334f5"></a>
## `parserutils_charset_codec_create`

Create a charset codec

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `charset` | `const: @char` | Target charset |
| `codec` | `@@parserutils_charset_codec` | Pointer to location to receive codec instance |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_create ( const char * charset , parserutils_charset_codec * * codec )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on bad parameters,
PARSERUTILS_NOMEM on memory exhaustion,
PARSERUTILS_BADENCODING on unsupported charset

**Call shape [`parserutils_charset_codec_create`](../text.lm2#L10013):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
```

**C implementation:** [codec.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-38)

Source: [codec.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-28) · [codec.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-91) · [LMX adapter: text.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10003) · [codec.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-92) · [LMX adapter: text.lm2:10003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10003)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_c049d180df59dd7c"></a>
## `parserutils_charset_codec_decode`

Decode a chunk of data in a codec's charset into UCS-4

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to use |
| `source` | `const: @@uint8_t` | Pointer to pointer to source data |
| `sourcelen` | `@size_t` | Pointer to length (in bytes) of source data |
| `dest` | `@@uint8_t` | Pointer to pointer to output buffer |
| `destlen` | `@size_t` | Pointer to length (in bytes) of output buffer |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_decode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

source, sourcelen, dest and destlen will be updated appropriately on exit

Call this with a source length of 0 to flush any buffers.

**Call shape [`parserutils_charset_codec_decode`](../text.lm2#L10308):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
```

**C implementation:** [codec.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-163)

Source: [codec.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-149) · [codec.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-110) · [LMX adapter: text.lm2:10292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10292) · [codec.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-111) · [LMX adapter: text.lm2:10292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10292)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_debcb3d5f7419d5a"></a>
## `parserutils_charset_codec_destroy`

Destroy a charset codec

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to destroy |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_destroy ( parserutils_charset_codec * codec )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_codec_destroy`](../text.lm2#L10702):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
```

**C implementation:** [codec.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-86)

Source: [codec.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-80) · [codec.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-94) · [LMX adapter: text.lm2:10695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10695) · [codec.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-95) · [LMX adapter: text.lm2:10695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10695)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_7bd8f79ee87a27f5"></a>
## `parserutils_charset_codec_encode`

Encode a chunk of UCS-4 data into a codec's charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to use |
| `source` | `const: @@uint8_t` | Pointer to pointer to source data |
| `sourcelen` | `@size_t` | Pointer to length (in bytes) of source data |
| `dest` | `@@uint8_t` | Pointer to pointer to output buffer |
| `destlen` | `@size_t` | Pointer to length (in bytes) of output buffer |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_encode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

source, sourcelen, dest and destlen will be updated appropriately on exit

**Call shape [`parserutils_charset_codec_encode`](../text.lm2#L10320):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
```

**C implementation:** [codec.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-136)

Source: [codec.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-124) · [codec.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-104) · [LMX adapter: text.lm2:10292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10292) · [codec.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-105) · [LMX adapter: text.lm2:10292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10292)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_4ddda6200d64308c"></a>
## `parserutils_charset_codec_reset`

Reset a charset codec

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to reset |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_reset ( parserutils_charset_codec * codec )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_codec_reset`](../text.lm2#L10709):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
```

<details>
<summary>Details from the library documentation</summary>

Clear a charset codec's encoding state

</details>

**C implementation:** [codec.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-182)

Source: [codec.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-176) · [codec.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-116) · [LMX adapter: text.lm2:10695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10695) · [codec.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-117) · [LMX adapter: text.lm2:10695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10695)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_ef302159dd710cef"></a>
## `parserutils_charset_codec_setopt`

Configure a charset codec

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to configure |
| `type` | `parserutils_charset_codec_opttype` | The codec option type to configure |
| `params` | `@parserutils_charset_codec_optparams` | Option-specific parameters |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_setopt ( parserutils_charset_codec * codec , parserutils_charset_codec_opttype type , parserutils_charset_codec_optparams * params )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_codec_setopt`](../text.lm2#L10336):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
```

**C implementation:** [codec.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-107)

Source: [codec.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-99) · [codec.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-98) · [LMX adapter: text.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10325) · [codec.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=en#line-99) · [LMX adapter: text.lm2:10325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10325)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_3cad491b1a01facf"></a>
## `parserutils_charset_mibenum_from_name`

Convert an encoding alias to a MIB enum value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alias` | `const: @char` | The alias to lookup |
| `len` | `size_t` | The length of the alias string |

**LMX result type:** `uint16_t`.

```c
uint16_t parserutils_charset_mibenum_from_name ( const char * alias , size_t len )
```

**Result:** The MIB enum value, or 0 if not found

**Call shape [`parserutils_charset_mibenum_from_name`](../text.lm2#L10027):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
```

<details>
<summary>Details from the library documentation</summary>

Retrieve the MIB enum value assigned to an encoding name

</details>

**C implementation:** [aliases.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-107)

Source: [aliases.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-100) · [mibenum.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=en#line-22) · [LMX adapter: text.lm2:10018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10018) · [mibenum.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=en#line-23) · [LMX adapter: text.lm2:10018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10018)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_cdf1f7738e4412c0"></a>
## `parserutils_charset_mibenum_is_unicode`

Determine if a MIB enum value represents a Unicode variant

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mibenum` | `uint16_t` | The MIB enum to consider |

**LMX result type:** `native_bool`.

```c
bool parserutils_charset_mibenum_is_unicode ( uint16_t mibenum )
```

**Result:** true if a Unicode variant, false otherwise

**Call shape [`parserutils_charset_mibenum_is_unicode`](../text.lm2#L10805):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
```

<details>
<summary>Details from the library documentation</summary>

Detect if a parserutils_charset is Unicode

</details>

**C implementation:** [aliases.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-147)

Source: [aliases.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-141) · [mibenum.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=en#line-26) · [LMX adapter: text.lm2:10798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10798) · [mibenum.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=en#line-27) · [LMX adapter: text.lm2:10798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10798)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_6840abf2d887854c"></a>
## `parserutils_charset_mibenum_to_name`

Convert a MIB enum value into an encoding alias

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mibenum` | `uint16_t` | The MIB enum value |

**LMX result type:** `const: @char`.

```c
const char * parserutils_charset_mibenum_to_name ( uint16_t mibenum )
```

**Result:** Pointer to canonical name, or NULL if not found

**Call shape [`parserutils_charset_mibenum_to_name`](../text.lm2#L10794):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
```

<a id="worked-capi_6840abf2d887854c"></a>
**LMX example · `parserutils_charset_mibenum_to_name`**

Save the address returned by `parserutils_charset_mibenum_to_name` and check it before accessing the data.

```lm2
const: @char: address := text\unicode\libparserutils\parserutils_charset_mibenum_to_name(mibenum)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Retrieve the canonical name of an encoding from the MIB enum

</details>

**C implementation:** [aliases.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-127)

Source: [aliases.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-121) · [mibenum.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=en#line-24) · [LMX adapter: text.lm2:10787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10787) · [mibenum.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=en#line-25) · [LMX adapter: text.lm2:10787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10787)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_93f153b163b8b053"></a>
## `parserutils_charset_utf16_char_byte_length`

Calculate the length (in bytes) of a UTF-16 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | Pointer to start of character |
| `len` | `@size_t` | Pointer to location to receive length |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_char_byte_length ( const uint8_t * s , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_char_byte_length`](../text.lm2#L10075):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
```

**C implementation:** [utf16.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-133)

Source: [utf16.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-126) · [utf16.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-31) · [LMX adapter: text.lm2:10066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10066)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_26c262fad9d07c2d"></a>
## `parserutils_charset_utf16_from_ucs4`

Convert a single UCS-4 character into a UTF-16 sequence

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ucs4` | `uint32_t` | The character to process (0 <= c <= 0x7FFFFFFF) (host endian) |
| `s` | `@uint8_t` | Pointer to 4 byte long output buffer |
| `len` | `@size_t` | Pointer to location to receive length of multibyte sequence |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_from_ucs4 ( uint32_t ucs4 , uint8_t * s , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_from_ucs4`](../text.lm2#L10563):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
```

**C implementation:** [utf16.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-70)

Source: [utf16.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-62) · [utf16.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-26) · [LMX adapter: text.lm2:10552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10552)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_4dea5386af0e80ae"></a>
## `parserutils_charset_utf16_length`

Calculate the length (in characters) of a bounded UTF-16 string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string |
| `max` | `size_t` | Maximum length |
| `len` | `@size_t` | Pointer to location to receive length of string |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_length ( const uint8_t * s , size_t max , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_length`](../text.lm2#L10099):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
```

**C implementation:** [utf16.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-102)

Source: [utf16.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-94) · [utf16.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-29) · [LMX adapter: text.lm2:10088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10088)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_160b021ed14ce03c"></a>
## `parserutils_charset_utf16_next`

Find next legal UTF-16 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string (assumed valid) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_next`](../text.lm2#L10179):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf16.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-186)

Source: [utf16.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-176) · [utf16.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-36) · [LMX adapter: text.lm2:10166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_0452c044155478b6"></a>
## `parserutils_charset_utf16_next_paranoid`

Find next legal UTF-16 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string (assumed to be of dubious validity) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_next_paranoid`](../text.lm2#L10189):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf16.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-214)

Source: [utf16.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-204) · [utf16.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-39) · [LMX adapter: text.lm2:10166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_d47d8579e47d8dd3"></a>
## `parserutils_charset_utf16_prev`

Find previous legal UTF-16 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string |
| `off` | `uint32_t` | Offset in the string to start at |
| `prevoff` | `@uint32_t` | Pointer to location to receive offset of first byte of previous legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_prev`](../text.lm2#L10152):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
```

**C implementation:** [utf16.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-158)

Source: [utf16.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-149) · [utf16.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-34) · [LMX adapter: text.lm2:10141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10141)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_f463b7e3aae915c8"></a>
## `parserutils_charset_utf16_to_ucs4`

Convert a UTF-16 sequence into a single UCS-4 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The sequence to process |
| `len` | `size_t` | Length of sequence in bytes |
| `ucs4` | `@uint32_t` | Pointer to location to receive UCS-4 character (host endian) |
| `clen` | `@size_t` | Pointer to location to receive byte length of UTF-16 sequence |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_to_ucs4`](../text.lm2#L10126):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
```

**C implementation:** [utf16.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-27)

Source: [utf16.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-18) · [utf16.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=en#line-24) · [LMX adapter: text.lm2:10113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10113)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_1463e704c4b4154e"></a>
## `parserutils_charset_utf8_char_byte_length`

Calculate the length (in bytes) of a UTF-8 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | Pointer to start of character |
| `len` | `@size_t` | Pointer to location to receive length |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_char_byte_length ( const uint8_t * s , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_char_byte_length`](../text.lm2#L10083):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
```

**C implementation:** [utf8.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-107)

Source: [utf8.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-100) · [utf8.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-31) · [LMX adapter: text.lm2:10066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10066)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_adc30cec288227d4"></a>
## `parserutils_charset_utf8_from_ucs4`

Convert a single UCS-4 character into a UTF-8 multibyte sequence

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ucs4` | `uint32_t` | The character to process (0 <= c <= 0x7FFFFFFF) (host endian) |
| `s` | `@@uint8_t` | Pointer to pointer to output buffer, updated on exit |
| `len` | `@size_t` | Pointer to length, in bytes, of output buffer, updated on exit |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_from_ucs4 ( uint32_t ucs4 , uint8_t * * s , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_from_ucs4`](../text.lm2#L10547):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
```

<details>
<summary>Details from the library documentation</summary>

Encoding of UCS values outside the UTF-16 plane has been removed from
RFC3629. This function conforms to RFC2279, however.

</details>

**C implementation:** [utf8.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-72)

Source: [utf8.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-61) · [utf8.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-26) · [LMX adapter: text.lm2:10536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10536)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2dff577fc7fcdab5"></a>
## `parserutils_charset_utf8_length`

Calculate the length (in characters) of a bounded UTF-8 string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string |
| `max` | `size_t` | Maximum length |
| `len` | `@size_t` | Pointer to location to receive length of string |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_length ( const uint8_t * s , size_t max , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_length`](../text.lm2#L10108):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
```

**C implementation:** [utf8.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-90)

Source: [utf8.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-82) · [utf8.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-29) · [LMX adapter: text.lm2:10088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10088)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2ae203aaf4047d5e"></a>
## `parserutils_charset_utf8_next`

Find next legal UTF-8 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string (assumed valid) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_next`](../text.lm2#L10199):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf8.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-146)

Source: [utf8.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-136) · [utf8.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-36) · [LMX adapter: text.lm2:10166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_8dd06372deeb00e9"></a>
## `parserutils_charset_utf8_next_paranoid`

Find next legal UTF-8 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string (assumed to be of dubious validity) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_next_paranoid`](../text.lm2#L10209):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf8.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-166)

Source: [utf8.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-156) · [utf8.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-39) · [LMX adapter: text.lm2:10166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_a13930b2a05273c6"></a>
## `parserutils_charset_utf8_prev`

Find previous legal UTF-8 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The string |
| `off` | `uint32_t` | Offset in the string to start at |
| `prevoff` | `@uint32_t` | Pointer to location to receive offset of first byte of previous legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_prev`](../text.lm2#L10161):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
```

**C implementation:** [utf8.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-126)

Source: [utf8.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-117) · [utf8.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-34) · [LMX adapter: text.lm2:10141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10141)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_cd9cb5717e85bcd9"></a>
## `parserutils_charset_utf8_to_ucs4`

Convert a UTF-8 multibyte sequence into a single UCS-4 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @uint8_t` | The sequence to process |
| `len` | `size_t` | Length of sequence |
| `ucs4` | `@uint32_t` | Pointer to location to receive UCS-4 character (host endian) |
| `clen` | `@size_t` | Pointer to location to receive byte length of UTF-8 sequence |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_to_ucs4`](../text.lm2#L10136):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
```

<details>
<summary>Details from the library documentation</summary>

Encoding of UCS values outside the UTF-16 plane has been removed from
RFC3629. This function conforms to RFC2279, however.

</details>

**C implementation:** [utf8.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-51)

Source: [utf8.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-39) · [utf8.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=en#line-24) · [LMX adapter: text.lm2:10113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10113)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

<a id="scenario-more_data_parserutils_utf8"></a>
**Convert a UTF-8 code point**

Decode the two-byte letter λ to Unicode code point U+03BB and encode it back as UTF-8. Its byte length differs from its character count.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libparserutils.lm2"

ParserutilsUtf8:
    return: int
    run:
        [2]uint8_t: input := [0xce, 0xbb]
        [4]uint8_t: output
        uint32_t: codepoint := 0
        size_t: length := 0
        Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 2, @codepoint, @length) = ParserutilsNative\PARSERUTILS_OK())
        Standard\assert(codepoint = 0x03bb && length = 2)
        @uint8_t: cursor := @output[0]
        length := 4
        Standard\assert(text\unicode\parserutils_charset_utf8_from_ucs4(codepoint, @cursor, @length) = ParserutilsNative\PARSERUTILS_OK())
        Standard\assert(cursor = @output[2])
        Standard\assert(length = 2 && Standard\memcmp(@input[0], @output[0], 2) = 0)
        Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 1, @codepoint, @length) = ParserutilsNative\PARSERUTILS_NEEDDATA())
        Standard\puts("UTF-8 lambda: U+03BB, 2 bytes; truncation detected")
        return: 0
```

Both conversions consume two bytes. A truncated one-byte sequence returns NEEDDATA because the parser needs its remaining byte.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.lm3&lang=en&ref=main#line-1)


<a id="method-capi_99e3cf4a3252993f"></a>
## `parserutils_error_from_string`

Convert a string to a parserutils error value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | String containing error name |
| `len` | `size_t` | Length of string (bytes) |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_error_from_string ( const char * str , size_t len )
```

**Result:** Error code, or PARSERUTILS_OK if unknown

**Call shape [`parserutils_error_from_string`](../text.lm2#L10040):**

```lm2
text\unicode\libparserutils\parserutils_error_from_string(input_str input_len)
```

<details>
<summary>Details from the library documentation</summary>

Convert a string representation of an error name to a parserutils error code

</details>

**C implementation:** [errors.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-59)

Source: [errors.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-52) · [errors.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=en#line-32) · [LMX adapter: text.lm2:10031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10031) · [errors.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=en#line-33) · [LMX adapter: text.lm2:10031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10031)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_63e55d793af8587b"></a>
## `parserutils_error_to_string`

Convert a parserutils error value to a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `parserutils_error` | The error code to convert |

**LMX result type:** `const: @char`.

```c
const char * parserutils_error_to_string ( parserutils_error error )
```

**Result:** Pointer to string representation of error, or NULL if unknown.

**Call shape [`parserutils_error_to_string`](../text.lm2#L10635):**

```lm2
text\unicode\libparserutils\parserutils_error_to_string(input_error)
```

<details>
<summary>Details from the library documentation</summary>

Convert a parserutils error code to a string

</details>

**C implementation:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

Source: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-12) · [errors.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=en#line-30) · [LMX adapter: text.lm2:10628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10628) · [errors.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=en#line-31) · [LMX adapter: text.lm2:10628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10628)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2c34957c0bb6eecd"></a>
## `parserutils_inputstream_advance`

Advance the stream's current position

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | The stream whose position to advance |
| `bytes` | `size_t` | The number of bytes to advance |

```c
static inline void parserutils_inputstream_advance ( parserutils_inputstream * stream , size_t bytes )
```

**Native result:** `void`.

**Call shape [`parserutils_inputstream_advance`](../text.lm2#L10405):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
```

**Implementation in header:** [inputstream.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-151) · [LMX adapter: text.lm2:10398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10398)

Source: [inputstream.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-145) · [LMX adapter: text.lm2:10398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10398) · [inputstream.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-151) · [LMX adapter: text.lm2:10398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10398)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:151 (libparserutils: parserutils_inputstream_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-151) · [LMX adapter: text.lm2:10398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10398)


<a id="method-capi_7942889af8a252d3"></a>
## `parserutils_inputstream_append`

Append data to an input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to append data to |
| `data` | `const: @uint8_t` | Data to append (in document charset), or NULL to flag EOF |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_append ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_inputstream_append`](../text.lm2#L10370):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
```

**C implementation:** [inputstream.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-169)

Source: [inputstream.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-161) · [inputstream.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-56) · [LMX adapter: text.lm2:10359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10359) · [inputstream.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-57) · [LMX adapter: text.lm2:10359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10359)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:57 (libparserutils: parserutils_inputstream_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-57) · [LMX adapter: text.lm2:10359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10359)


<a id="method-capi_b0ea4f7728cf491e"></a>
## `parserutils_inputstream_change_charset`

Change the document charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to modify |
| `enc` | `const: @char` | Charset name |
| `source` | `uint32_t` | Charset source identifier |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_change_charset ( parserutils_inputstream * stream , const char * enc , uint32_t source )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on invalid parameters,
PARSERUTILS_INVALID if called after data has been read from stream,
PARSERUTILS_BADENCODING if the encoding is unsupported,
PARSERUTILS_NOMEM on memory exhaustion.

**Call shape [`parserutils_inputstream_change_charset`](../text.lm2#L10354):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
```

<details>
<summary>Details from the library documentation</summary>

Change the source charset of the input stream

</details>

**C implementation:** [inputstream.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-321)

Source: [inputstream.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-309) · [inputstream.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-174) · [LMX adapter: text.lm2:10341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10341) · [inputstream.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-175) · [LMX adapter: text.lm2:10341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10341)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:175 (libparserutils: parserutils_inputstream_change_charset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-175) · [LMX adapter: text.lm2:10341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10341)


<a id="method-capi_4df13508fa7c1813"></a>
## `parserutils_inputstream_create`

Create an input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `const: @char` | Document charset, or NULL to autodetect |
| `encsrc` | `uint32_t` | Value for encoding source, if specified, or 0 |
| `csdetect` | `parserutils_charset_detect_func` | Charset detection function, or NULL |
| `stream` | `@@parserutils_inputstream` | Pointer to location to receive stream instance |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_create ( const char * enc , uint32_t encsrc , parserutils_charset_detect_func csdetect , parserutils_inputstream * * stream )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on bad parameters,
PARSERUTILS_NOMEM on memory exhaustion,
PARSERUTILS_BADENCODING on unsupported encoding

The value 0 is defined as being the lowest priority encoding source
(i.e. the default fallback encoding). Beyond this, no further
interpretation is made upon the encoding source.

**Call shape [`parserutils_inputstream_create`](../text.lm2#L10061):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
```

**C implementation:** [inputstream.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-59)

Source: [inputstream.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-43) · [inputstream.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-48) · [LMX adapter: text.lm2:10045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10045) · [inputstream.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-49) · [LMX adapter: text.lm2:10045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10045)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:49 (libparserutils: parserutils_inputstream_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-49) · [LMX adapter: text.lm2:10045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10045)


<a id="method-capi_9cf443765e870cef"></a>
## `parserutils_inputstream_destroy`

Destroy an input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to destroy |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_destroy ( parserutils_inputstream * stream )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_inputstream_destroy`](../text.lm2#L10721):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
```

**C implementation:** [inputstream.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-144)

Source: [inputstream.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-138) · [inputstream.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-52) · [LMX adapter: text.lm2:10714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10714) · [inputstream.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-53) · [LMX adapter: text.lm2:10714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10714)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:53 (libparserutils: parserutils_inputstream_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-53) · [LMX adapter: text.lm2:10714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10714)


<a id="method-capi_935aadb691a208c5"></a>
## `parserutils_inputstream_insert`

Insert data into stream at current location

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to insert into |
| `data` | `const: @uint8_t` | Data to insert (UTF-8 encoded) |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_insert ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_inputstream_insert`](../text.lm2#L10379):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
```

**C implementation:** [inputstream.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-195)

Source: [inputstream.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-187) · [inputstream.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-60) · [LMX adapter: text.lm2:10359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10359) · [inputstream.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-61) · [LMX adapter: text.lm2:10359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10359)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:61 (libparserutils: parserutils_inputstream_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-61) · [LMX adapter: text.lm2:10359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10359)


<a id="method-capi_4a25dca357aa3913"></a>
## `parserutils_inputstream_peek`

Look at the character in the stream that starts at offset bytes from the cursor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Stream to look in |
| `offset` | `size_t` | Byte offset of start of character |
| `ptr` | `const: @@uint8_t` | Pointer to location to receive pointer to character data |
| `length` | `@size_t` | Pointer to location to receive character length (in bytes) |

**LMX result type:** `parserutils_error`.

```c
static inline parserutils_error parserutils_inputstream_peek ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )
```

**Result:** PARSERUTILS_OK on success,
_NEEDDATA on reaching the end of available input,
_EOF on reaching the end of all input,
_BADENCODING if the input cannot be decoded,
_NOMEM on memory exhaustion,
_BADPARM if bad parameters are passed.

Once the character pointed to by the result of this call has been advanced
past (i.e. parserutils_inputstream_advance has caused the stream cursor to
pass over the character), then no guarantee is made as to the validity of
the data pointed to. Thus, any attempt to dereference the pointer after
advancing past the data it points to is a bug.

**Call shape [`parserutils_inputstream_peek`](../text.lm2#L10428):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
```

**Implementation in header:** [inputstream.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-91) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410)

Source: [inputstream.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-70) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410) · [inputstream.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-91) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:91 (libparserutils: parserutils_inputstream_peek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-91) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410)


<a id="method-capi_b79a2aa160f8aa4c"></a>
## `parserutils_inputstream_peek_slow`

Slow form of css_inputstream_peek.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Stream to look in |
| `offset` | `size_t` | Byte offset of start of character |
| `ptr` | `const: @@uint8_t` | Pointer to location to receive pointer to character data |
| `length` | `@size_t` | Pointer to location to receive character length (in bytes) |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_peek_slow ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )
```

**Result:** PARSERUTILS_OK on success,
_NEEDDATA on reaching the end of available input,
_EOF on reaching the end of all input,
_BADENCODING if the input cannot be decoded,
_NOMEM on memory exhaustion,
_BADPARM if bad parameters are passed.

Once the character pointed to by the result of this call has been advanced
past (i.e. parserutils_inputstream_advance has caused the stream cursor to
pass over the character), then no guarantee is made as to the validity of
the data pointed to. Thus, any attempt to dereference the pointer after
advancing past the data it points to is a bug.

**Call shape [`parserutils_inputstream_peek_slow`](../text.lm2#L10443):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
```

<details>
<summary>Details from the library documentation</summary>

Look at the character in the stream that starts at
offset bytes from the cursor (slow version)

</details>

**C implementation:** [inputstream.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-232)

Source: [inputstream.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-211) · [inputstream.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-65) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410) · [inputstream.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-66) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:66 (libparserutils: parserutils_inputstream_peek_slow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-66) · [LMX adapter: text.lm2:10410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10410)


<a id="method-capi_b4999d551a756095"></a>
## `parserutils_inputstream_read_charset`

Read the document charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to query |
| `source` | `@uint32_t` | Pointer to location to receive charset source identifier |

**LMX result type:** `const: @char`.

```c
const char * parserutils_inputstream_read_charset ( parserutils_inputstream * stream , uint32_t * source )
```

**Result:** Pointer to charset name (constant; do not free)

**Call shape [`parserutils_inputstream_read_charset`](../text.lm2#L10393):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
```

<details>
<summary>Details from the library documentation</summary>

Read the source charset of the input stream

</details>

**C implementation:** [inputstream.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-292)

Source: [inputstream.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-285) · [inputstream.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-171) · [LMX adapter: text.lm2:10384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10384) · [inputstream.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-172) · [LMX adapter: text.lm2:10384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10384)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: inputstream.h:172 (libparserutils: parserutils_inputstream_read_charset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-172) · [LMX adapter: text.lm2:10384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10384)


<a id="method-capi_9ff3080f9aa1aa5d"></a>
## `parserutils_stack_create`

Create a stack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item_size` | `size_t` | Length, in bytes, of an item in the stack |
| `chunk_size` | `size_t` | Number of stack slots in a chunk |
| `stack` | `@@parserutils_stack` | Pointer to location to receive stack instance |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_stack_create ( size_t item_size , size_t chunk_size , parserutils_stack * * stack )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on bad parameters
PARSERUTILS_NOMEM on memory exhaustion

**Call shape [`parserutils_stack_create`](../text.lm2#L10515):**

```lm2
text\unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
```

**C implementation:** [stack.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-35)

Source: [stack.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-25) · [stack.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=en#line-24) · [LMX adapter: text.lm2:10504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10504)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_ef8677069caf987b"></a>
## `parserutils_stack_destroy`

Destroy a stack instance

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@parserutils_stack` | The stack to destroy |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_stack_destroy ( parserutils_stack * stack )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_stack_destroy`](../text.lm2#L10733):**

```lm2
text\unicode\libparserutils\parserutils_stack_destroy(input_stack)
```

**C implementation:** [stack.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-69)

Source: [stack.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-63) · [stack.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=en#line-26) · [LMX adapter: text.lm2:10726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10726)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_911edf4d67cb15ec"></a>
## `parserutils_stack_get_current`

Retrieve a pointer to the current item on the stack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@parserutils_stack` | The stack to inspect |

**LMX result type:** `@`.

```c
void * parserutils_stack_get_current ( parserutils_stack * stack )
```

**Result:** Pointer to item on stack, or NULL if none

**Call shape [`parserutils_stack_get_current`](../text.lm2#L10744):**

```lm2
text\unicode\libparserutils\parserutils_stack_get_current(input_stack)
```

**C implementation:** [stack.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-151)

Source: [stack.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-145) · [stack.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=en#line-32) · [LMX adapter: text.lm2:10737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10737)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_62acb99751c38669"></a>
## `parserutils_stack_pop`

Pop an item off a stack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@parserutils_stack` | The stack to pop from |
| `item` | `@` | Pointer to location to receive popped item, or NULL |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_stack_pop ( parserutils_stack * stack , void * item )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_stack_pop`](../text.lm2#L10471):**

```lm2
text\unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
```

**C implementation:** [stack.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-126)

Source: [stack.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-119) · [stack.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=en#line-30) · [LMX adapter: text.lm2:10462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10462)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_8ab6e302a470f631"></a>
## `parserutils_stack_push`

Push an item onto the stack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@parserutils_stack` | The stack to push onto |
| `item` | `const: @` | The item to push |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_stack_push ( parserutils_stack * stack , const void * item )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_stack_push`](../text.lm2#L10457):**

```lm2
text\unicode\libparserutils\parserutils_stack_push(input_stack input_item)
```

**C implementation:** [stack.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-87)

Source: [stack.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-80) · [stack.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=en#line-28) · [LMX adapter: text.lm2:10448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10448)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_711ead8bf76592cd"></a>
## `parserutils_vector_append`

Append an item to the vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@parserutils_vector` | The vector to append to |
| `item` | `@` | The item to append |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_vector_append ( parserutils_vector * vector , void * item )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_vector_append`](../text.lm2#L10485):**

```lm2
text\unicode\libparserutils\parserutils_vector_append(input_vector input_item)
```

**C implementation:** [vector.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-87)

Source: [vector.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-80) · [vector.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-28) · [LMX adapter: text.lm2:10476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10476)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:28 (libparserutils: parserutils_vector_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-28) · [LMX adapter: text.lm2:10476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10476)


<a id="method-capi_184c390952db5836"></a>
## `parserutils_vector_clear`

Clear a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@parserutils_vector` | The vector to clear |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_vector_clear ( parserutils_vector * vector )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_vector_clear`](../text.lm2#L10756):**

```lm2
text\unicode\libparserutils\parserutils_vector_clear(input_vector)
```

**C implementation:** [vector.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-136)

Source: [vector.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-130) · [vector.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-30) · [LMX adapter: text.lm2:10749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10749)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:30 (libparserutils: parserutils_vector_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-30) · [LMX adapter: text.lm2:10749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10749)


<a id="method-capi_08a182e582fef122"></a>
## `parserutils_vector_create`

Create a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `item_size` | `size_t` | Length, in bytes, of an item in the vector |
| `chunk_size` | `size_t` | Number of vector slots in a chunk |
| `vector` | `@@parserutils_vector` | Pointer to location to receive vector instance |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_vector_create ( size_t item_size , size_t chunk_size , parserutils_vector * * vector )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on bad parameters,
PARSERUTILS_NOMEM on memory exhaustion

**Call shape [`parserutils_vector_create`](../text.lm2#L10531):**

```lm2
text\unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
```

**C implementation:** [vector.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-35)

Source: [vector.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-25) · [vector.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-24) · [LMX adapter: text.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10520)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:24 (libparserutils: parserutils_vector_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-24) · [LMX adapter: text.lm2:10520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10520)


<a id="method-capi_74e0c63baae83f74"></a>
## `parserutils_vector_destroy`

Destroy a vector instance

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@parserutils_vector` | The vector to destroy |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_vector_destroy ( parserutils_vector * vector )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_vector_destroy`](../text.lm2#L10763):**

```lm2
text\unicode\libparserutils\parserutils_vector_destroy(input_vector)
```

**C implementation:** [vector.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-69)

Source: [vector.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-63) · [vector.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-26) · [LMX adapter: text.lm2:10749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10749)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:26 (libparserutils: parserutils_vector_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-26) · [LMX adapter: text.lm2:10749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10749)


<a id="method-capi_8c0aae38811a975b"></a>
## `parserutils_vector_get_length`

Acquire the length (in items) of the vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@parserutils_vector` | The vector to interrogate. |
| `length` | `@size_t` | Pointer to location to receive length information. |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_vector_get_length ( parserutils_vector * vector , size_t * length )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_vector_get_length`](../text.lm2#L10499):**

```lm2
text\unicode\libparserutils\parserutils_vector_get_length(input_vector input_length)
```

<a id="worked-capi_8c0aae38811a975b"></a>
**LMX example · `parserutils_vector_get_length`**

Collect the inputs of `parserutils_vector_get_length` in one method description.

```lm2
ReadParserutilsVectorGetLength:
    @text\unicode\libparserutils\parserutils_vector: vector
    @size_t: length
    return: text\unicode\libparserutils\parserutils_error
    run:
        return: text\unicode\libparserutils\parserutils_vector_get_length(vector length)
```

Calling `run` yields a `parserutils_error` value that another method of the same input type can receive.

**C implementation:** [vector.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-175)

Source: [vector.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-168) · [vector.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-32) · [LMX adapter: text.lm2:10490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10490)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:32 (libparserutils: parserutils_vector_get_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-32) · [LMX adapter: text.lm2:10490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10490)


<a id="method-capi_0682add936719ca5"></a>
## `parserutils_vector_iterate`

Iterate over a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `const: @parserutils_vector` | The vector to iterate over |
| `ctx` | `@int32_t` | Pointer to an integer for the iterator to use as context. |

**LMX result type:** `const: @`.

```c
const void * parserutils_vector_iterate ( const parserutils_vector * vector , int32_t * ctx )
```

**Result:** Pointer to current item, or NULL if no more

**Call shape [`parserutils_vector_iterate`](../text.lm2#L10237):**

```lm2
text\unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
```

<a id="worked-capi_0682add936719ca5"></a>
**LMX example · `parserutils_vector_iterate`**

Save the address returned by `parserutils_vector_iterate` and check it before accessing the data.

```lm2
const: @: address := text\unicode\libparserutils\parserutils_vector_iterate(vector ctx)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

note: The value pointed to by `ctx` must be zero to begin the iteration.

</details>

**C implementation:** [vector.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-198)

Source: [vector.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-189) · [vector.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-34) · [LMX adapter: text.lm2:10228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10228)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:34 (libparserutils: parserutils_vector_iterate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-34) · [LMX adapter: text.lm2:10228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10228)


<a id="method-capi_ab370ec5422c0da5"></a>
## `parserutils_vector_peek`

Peek at an item in a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `const: @parserutils_vector` | The vector to iterate over |
| `ctx` | `int32_t` | Integer for the iterator to use as context. |

**LMX result type:** `const: @`.

```c
const void * parserutils_vector_peek ( const parserutils_vector * vector , int32_t ctx )
```

**Result:** Pointer to item, or NULL if no more

**Call shape [`parserutils_vector_peek`](../text.lm2#L10223):**

```lm2
text\unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
```

**C implementation:** [vector.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-223)

Source: [vector.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-216) · [vector.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-36) · [LMX adapter: text.lm2:10214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10214)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:36 (libparserutils: parserutils_vector_peek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-36) · [LMX adapter: text.lm2:10214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10214)


<a id="method-capi_185e653fa767d1be"></a>
## `parserutils_vector_remove_last`

Remove the last item from a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@parserutils_vector` | The vector to remove from |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_vector_remove_last ( parserutils_vector * vector )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_vector_remove_last`](../text.lm2#L10770):**

```lm2
text\unicode\libparserutils\parserutils_vector_remove_last(input_vector)
```

**C implementation:** [vector.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-155)

Source: [vector.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-149) · [vector.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-31) · [LMX adapter: text.lm2:10749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10749)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: vector.h:31 (libparserutils: parserutils_vector_remove_last)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=en#line-31) · [LMX adapter: text.lm2:10749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10749)
