# netsurf_extra:libparserutils — method reference

Pinned source version: `0.2.5`. License: MIT.

<a id="example"></a>
## LMX example · `parserutils_charset_mibenum_from_name`

Resolve the name `UTF-8` to a numeric character set identifier. Pass the five bytes of the name.

```lm2
CharsetNumber:
    const_char_ptr: alias
    return: uint16_t
    run:
        size_t: length 5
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
| `data` | `const_uint8_t_ptr` | The data to append |
| `len` | `size_t` | The length, in bytes, of the data to append |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_append ( parserutils_buffer * buffer , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

**Call shape [`parserutils_buffer_append`](../text.lm2#L10342):**

```lm2
text\unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
```

**C implementation:** [buffer.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-120)

Source: [buffer.c:112](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L112) · [buffer.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)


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

Source: [buffer.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33) · [buffer.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libparserutils/src/utils/buffer.c#L139) · [buffer.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libparserutils/src/utils/buffer.c#L140)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_appendv](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33)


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

**Call shape [`parserutils_buffer_create`](../text.lm2#L10870):**

```lm2
text\unicode\libparserutils\parserutils_buffer_create(input_buffer)
```

**C implementation:** [buffer.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-23)

Source: [buffer.c:15](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L15) · [buffer.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)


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

**Call shape [`parserutils_buffer_destroy`](../text.lm2#L10766):**

```lm2
text\unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
```

**C implementation:** [buffer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-55)

Source: [buffer.c:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L49) · [buffer.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)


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

**Call shape [`parserutils_buffer_discard`](../text.lm2#L10376):**

```lm2
text\unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
```

**C implementation:** [buffer.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-208)

Source: [buffer.c:200](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L200) · [buffer.h:37](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_discard](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)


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

**Call shape [`parserutils_buffer_grow`](../text.lm2#L10773):**

```lm2
text\unicode\libparserutils\parserutils_buffer_grow(input_buffer)
```

**C implementation:** [buffer.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-235)

Source: [buffer.c:229](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L229) · [buffer.h:40](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_grow](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)


<a id="method-capi_acf24a41f17c67d9"></a>
## `parserutils_buffer_insert`

Insert data into a memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@parserutils_buffer` | The buffer to insert into |
| `offset` | `size_t` | The offset into the buffer to insert at |
| `data` | `const_uint8_t_ptr` | The data to insert |
| `len` | `size_t` | The length, in bytes, of the data to insert |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_insert ( parserutils_buffer * buffer , size_t offset , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_buffer_insert`](../text.lm2#L10360):**

```lm2
text\unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
```

**C implementation:** [buffer.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-175)

Source: [buffer.c:166](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L166) · [buffer.h:35](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_insert](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)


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

**Call shape [`parserutils_buffer_randomise`](../text.lm2#L10778):**

```lm2
text\unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
```

**C implementation:** [buffer.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-249)

Source: [buffer.h:42](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_randomise](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)


<a id="method-capi_04c781057d8334f5"></a>
## `parserutils_charset_codec_create`

Create a charset codec

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `charset` | `const_char_ptr` | Target charset |
| `codec` | `@@parserutils_charset_codec` | Pointer to location to receive codec instance |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_create ( const char * charset , parserutils_charset_codec * * codec )
```

**Result:** PARSERUTILS_OK on success,
PARSERUTILS_BADPARM on bad parameters,
PARSERUTILS_NOMEM on memory exhaustion,
PARSERUTILS_BADENCODING on unsupported charset

**Call shape [`parserutils_charset_codec_create`](../text.lm2#L10102):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
```

**C implementation:** [codec.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-38)

Source: [codec.c:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L28) · [codec.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L91) · [codec.h:92](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L92)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_c049d180df59dd7c"></a>
## `parserutils_charset_codec_decode`

Decode a chunk of data in a codec's charset into UCS-4

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to use |
| `source` | `const_uint8_t_ptr_ptr` | Pointer to pointer to source data |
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

**Call shape [`parserutils_charset_codec_decode`](../text.lm2#L10397):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
```

**C implementation:** [codec.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-163)

Source: [codec.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L149) · [codec.h:110](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L110) · [codec.h:111](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L111)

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

**Call shape [`parserutils_charset_codec_destroy`](../text.lm2#L10790):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
```

**C implementation:** [codec.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-86)

Source: [codec.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L80) · [codec.h:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L94) · [codec.h:95](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L95)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_7bd8f79ee87a27f5"></a>
## `parserutils_charset_codec_encode`

Encode a chunk of UCS-4 data into a codec's charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | The codec to use |
| `source` | `const_uint8_t_ptr_ptr` | Pointer to pointer to source data |
| `sourcelen` | `@size_t` | Pointer to length (in bytes) of source data |
| `dest` | `@@uint8_t` | Pointer to pointer to output buffer |
| `destlen` | `@size_t` | Pointer to length (in bytes) of output buffer |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_encode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise.

source, sourcelen, dest and destlen will be updated appropriately on exit

**Call shape [`parserutils_charset_codec_encode`](../text.lm2#L10409):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
```

**C implementation:** [codec.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-136)

Source: [codec.c:124](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L124) · [codec.h:104](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L104) · [codec.h:105](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L105)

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

**Call shape [`parserutils_charset_codec_reset`](../text.lm2#L10797):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
```

<details>
<summary>Details from the library documentation</summary>

Clear a charset codec's encoding state

</details>

**C implementation:** [codec.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-182)

Source: [codec.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L176) · [codec.h:116](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L116) · [codec.h:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L117)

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

**Call shape [`parserutils_charset_codec_setopt`](../text.lm2#L10425):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
```

**C implementation:** [codec.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-107)

Source: [codec.c:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L99) · [codec.h:98](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L98) · [codec.h:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L99)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_3cad491b1a01facf"></a>
## `parserutils_charset_mibenum_from_name`

Convert an encoding alias to a MIB enum value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alias` | `const_char_ptr` | The alias to lookup |
| `len` | `size_t` | The length of the alias string |

**LMX result type:** `uint16_t`.

```c
uint16_t parserutils_charset_mibenum_from_name ( const char * alias , size_t len )
```

**Result:** The MIB enum value, or 0 if not found

**Call shape [`parserutils_charset_mibenum_from_name`](../text.lm2#L10116):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
```

<details>
<summary>Details from the library documentation</summary>

Retrieve the MIB enum value assigned to an encoding name

</details>

**C implementation:** [aliases.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-107)

Source: [aliases.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L100) · [mibenum.h:22](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L22) · [mibenum.h:23](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L23)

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

**Call shape [`parserutils_charset_mibenum_is_unicode`](../text.lm2#L10893):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
```

<details>
<summary>Details from the library documentation</summary>

Detect if a parserutils_charset is Unicode

</details>

**C implementation:** [aliases.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-147)

Source: [aliases.c:141](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L141) · [mibenum.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L26) · [mibenum.h:27](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L27)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_6840abf2d887854c"></a>
## `parserutils_charset_mibenum_to_name`

Convert a MIB enum value into an encoding alias

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mibenum` | `uint16_t` | The MIB enum value |

**LMX result type:** `const_char_ptr`.

```c
const char * parserutils_charset_mibenum_to_name ( uint16_t mibenum )
```

**Result:** Pointer to canonical name, or NULL if not found

**Call shape [`parserutils_charset_mibenum_to_name`](../text.lm2#L10882):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
```

<a id="worked-capi_6840abf2d887854c"></a>
**LMX example · `parserutils_charset_mibenum_to_name`**

Save the address returned by `parserutils_charset_mibenum_to_name` and check it before accessing the data.

```lm2
const_char_ptr: address text\unicode\libparserutils\parserutils_charset_mibenum_to_name(mibenum)
int: hasAddress address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Retrieve the canonical name of an encoding from the MIB enum

</details>

**C implementation:** [aliases.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-127)

Source: [aliases.c:121](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L121) · [mibenum.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L24) · [mibenum.h:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L25)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_93f153b163b8b053"></a>
## `parserutils_charset_utf16_char_byte_length`

Calculate the length (in bytes) of a UTF-16 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | Pointer to start of character |
| `len` | `@size_t` | Pointer to location to receive length |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_char_byte_length ( const uint8_t * s , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_char_byte_length`](../text.lm2#L10164):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
```

**C implementation:** [utf16.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-133)

Source: [utf16.c:126](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L126) · [utf16.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L31)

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

**Call shape [`parserutils_charset_utf16_from_ucs4`](../text.lm2#L10652):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
```

**C implementation:** [utf16.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-70)

Source: [utf16.c:62](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L62) · [utf16.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L26)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_4dea5386af0e80ae"></a>
## `parserutils_charset_utf16_length`

Calculate the length (in characters) of a bounded UTF-16 string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string |
| `max` | `size_t` | Maximum length |
| `len` | `@size_t` | Pointer to location to receive length of string |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_length ( const uint8_t * s , size_t max , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_length`](../text.lm2#L10188):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
```

**C implementation:** [utf16.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-102)

Source: [utf16.c:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L94) · [utf16.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L29)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_160b021ed14ce03c"></a>
## `parserutils_charset_utf16_next`

Find next legal UTF-16 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string (assumed valid) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_next`](../text.lm2#L10268):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf16.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-186)

Source: [utf16.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L176) · [utf16.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L36)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_0452c044155478b6"></a>
## `parserutils_charset_utf16_next_paranoid`

Find next legal UTF-16 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string (assumed to be of dubious validity) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_next_paranoid`](../text.lm2#L10278):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf16.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-214)

Source: [utf16.c:204](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L204) · [utf16.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L39)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_d47d8579e47d8dd3"></a>
## `parserutils_charset_utf16_prev`

Find previous legal UTF-16 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string |
| `off` | `uint32_t` | Offset in the string to start at |
| `prevoff` | `@uint32_t` | Pointer to location to receive offset of first byte of previous legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_prev`](../text.lm2#L10241):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
```

**C implementation:** [utf16.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-158)

Source: [utf16.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L149) · [utf16.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L34)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_f463b7e3aae915c8"></a>
## `parserutils_charset_utf16_to_ucs4`

Convert a UTF-16 sequence into a single UCS-4 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The sequence to process |
| `len` | `size_t` | Length of sequence in bytes |
| `ucs4` | `@uint32_t` | Pointer to location to receive UCS-4 character (host endian) |
| `clen` | `@size_t` | Pointer to location to receive byte length of UTF-16 sequence |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf16_to_ucs4`](../text.lm2#L10215):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
```

**C implementation:** [utf16.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-27)

Source: [utf16.c:18](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L18) · [utf16.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L24)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_1463e704c4b4154e"></a>
## `parserutils_charset_utf8_char_byte_length`

Calculate the length (in bytes) of a UTF-8 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | Pointer to start of character |
| `len` | `@size_t` | Pointer to location to receive length |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_char_byte_length ( const uint8_t * s , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_char_byte_length`](../text.lm2#L10172):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
```

**C implementation:** [utf8.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-107)

Source: [utf8.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L100) · [utf8.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L31)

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

**Call shape [`parserutils_charset_utf8_from_ucs4`](../text.lm2#L10636):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
```

<details>
<summary>Details from the library documentation</summary>

Encoding of UCS values outside the UTF-16 plane has been removed from
RFC3629. This function conforms to RFC2279, however.

</details>

**C implementation:** [utf8.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-72)

Source: [utf8.c:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L61) · [utf8.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L26)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2dff577fc7fcdab5"></a>
## `parserutils_charset_utf8_length`

Calculate the length (in characters) of a bounded UTF-8 string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string |
| `max` | `size_t` | Maximum length |
| `len` | `@size_t` | Pointer to location to receive length of string |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_length ( const uint8_t * s , size_t max , size_t * len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_length`](../text.lm2#L10197):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
```

**C implementation:** [utf8.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-90)

Source: [utf8.c:82](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L82) · [utf8.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L29)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2ae203aaf4047d5e"></a>
## `parserutils_charset_utf8_next`

Find next legal UTF-8 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string (assumed valid) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_next`](../text.lm2#L10288):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf8.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-146)

Source: [utf8.c:136](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L136) · [utf8.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L36)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_8dd06372deeb00e9"></a>
## `parserutils_charset_utf8_next_paranoid`

Find next legal UTF-8 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string (assumed to be of dubious validity) |
| `len` | `uint32_t` | Maximum offset in string |
| `off` | `uint32_t` | Offset in the string to start at |
| `nextoff` | `@uint32_t` | Pointer to location to receive offset of first byte of next legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_next_paranoid`](../text.lm2#L10298):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
```

**C implementation:** [utf8.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-166)

Source: [utf8.c:156](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L156) · [utf8.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L39)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_a13930b2a05273c6"></a>
## `parserutils_charset_utf8_prev`

Find previous legal UTF-8 char in string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The string |
| `off` | `uint32_t` | Offset in the string to start at |
| `prevoff` | `@uint32_t` | Pointer to location to receive offset of first byte of previous legal character |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_prev`](../text.lm2#L10250):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
```

**C implementation:** [utf8.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-126)

Source: [utf8.c:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L117) · [utf8.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L34)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_cd9cb5717e85bcd9"></a>
## `parserutils_charset_utf8_to_ucs4`

Convert a UTF-8 multibyte sequence into a single UCS-4 character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_uint8_t_ptr` | The sequence to process |
| `len` | `size_t` | Length of sequence |
| `ucs4` | `@uint32_t` | Pointer to location to receive UCS-4 character (host endian) |
| `clen` | `@size_t` | Pointer to location to receive byte length of UTF-8 sequence |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_charset_utf8_to_ucs4`](../text.lm2#L10225):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
```

<details>
<summary>Details from the library documentation</summary>

Encoding of UCS values outside the UTF-16 plane has been removed from
RFC3629. This function conforms to RFC2279, however.

</details>

**C implementation:** [utf8.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-51)

Source: [utf8.c:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L39) · [utf8.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L24)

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
        [2]uint8_t: input [0xce, 0xbb]
        [4]uint8_t: output
        uint32_t: codepoint 0
        size_t: length 0
        Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 2, @codepoint, @length) = ParserutilsNative\PARSERUTILS_OK())
        Standard\assert(codepoint = 0x03bb && length = 2)
        @uint8_t: cursor @output[0]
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
| `str` | `const_char_ptr` | String containing error name |
| `len` | `size_t` | Length of string (bytes) |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_error_from_string ( const char * str , size_t len )
```

**Result:** Error code, or PARSERUTILS_OK if unknown

**Call shape [`parserutils_error_from_string`](../text.lm2#L10129):**

```lm2
text\unicode\libparserutils\parserutils_error_from_string(input_str input_len)
```

<details>
<summary>Details from the library documentation</summary>

Convert a string representation of an error name to a parserutils error code

</details>

**C implementation:** [errors.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-59)

Source: [errors.c:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L52) · [errors.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L32) · [errors.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L33)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_63e55d793af8587b"></a>
## `parserutils_error_to_string`

Convert a parserutils error value to a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `parserutils_error` | The error code to convert |

**LMX result type:** `const_char_ptr`.

```c
const char * parserutils_error_to_string ( parserutils_error error )
```

**Result:** Pointer to string representation of error, or NULL if unknown.

**Call shape [`parserutils_error_to_string`](../text.lm2#L10724):**

```lm2
text\unicode\libparserutils\parserutils_error_to_string(input_error)
```

<details>
<summary>Details from the library documentation</summary>

Convert a parserutils error code to a string

</details>

**C implementation:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

Source: [errors.c:12](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L12) · [errors.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L30) · [errors.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L31)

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

**Call shape [`parserutils_inputstream_advance`](../text.lm2#L10494):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
```

**Implementation in header:** [inputstream.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-151)

Source: [inputstream.h:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L145) · [inputstream.h:151](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_advance](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)


<a id="method-capi_7942889af8a252d3"></a>
## `parserutils_inputstream_append`

Append data to an input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to append data to |
| `data` | `const_uint8_t_ptr` | Data to append (in document charset), or NULL to flag EOF |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_append ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_inputstream_append`](../text.lm2#L10459):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
```

**C implementation:** [inputstream.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-169)

Source: [inputstream.c:161](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L161) · [inputstream.h:56](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L56) · [inputstream.h:57](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L57)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L57)


<a id="method-capi_b0ea4f7728cf491e"></a>
## `parserutils_inputstream_change_charset`

Change the document charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to modify |
| `enc` | `const_char_ptr` | Charset name |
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

**Call shape [`parserutils_inputstream_change_charset`](../text.lm2#L10443):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
```

<details>
<summary>Details from the library documentation</summary>

Change the source charset of the input stream

</details>

**C implementation:** [inputstream.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-321)

Source: [inputstream.c:309](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L309) · [inputstream.h:174](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L174) · [inputstream.h:175](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L175)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_change_charset](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L175)


<a id="method-capi_4df13508fa7c1813"></a>
## `parserutils_inputstream_create`

Create an input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `const_char_ptr` | Document charset, or NULL to autodetect |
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

**Call shape [`parserutils_inputstream_create`](../text.lm2#L10150):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
```

**C implementation:** [inputstream.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-59)

Source: [inputstream.c:43](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L43) · [inputstream.h:48](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L48) · [inputstream.h:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L49)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L49)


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

**Call shape [`parserutils_inputstream_destroy`](../text.lm2#L10809):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
```

**C implementation:** [inputstream.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-144)

Source: [inputstream.c:138](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L138) · [inputstream.h:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L52) · [inputstream.h:53](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L53)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L53)


<a id="method-capi_935aadb691a208c5"></a>
## `parserutils_inputstream_insert`

Insert data into stream at current location

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to insert into |
| `data` | `const_uint8_t_ptr` | Data to insert (UTF-8 encoded) |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_insert ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_inputstream_insert`](../text.lm2#L10468):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
```

**C implementation:** [inputstream.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-195)

Source: [inputstream.c:187](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L187) · [inputstream.h:60](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L60) · [inputstream.h:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L61)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_insert](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L61)


<a id="method-capi_4a25dca357aa3913"></a>
## `parserutils_inputstream_peek`

Look at the character in the stream that starts at offset bytes from the cursor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Stream to look in |
| `offset` | `size_t` | Byte offset of start of character |
| `ptr` | `const_uint8_t_ptr_ptr` | Pointer to location to receive pointer to character data |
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

**Call shape [`parserutils_inputstream_peek`](../text.lm2#L10517):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
```

**Implementation in header:** [inputstream.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-91)

Source: [inputstream.h:70](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L70) · [inputstream.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_peek](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)


<a id="method-capi_b79a2aa160f8aa4c"></a>
## `parserutils_inputstream_peek_slow`

Slow form of css_inputstream_peek.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Stream to look in |
| `offset` | `size_t` | Byte offset of start of character |
| `ptr` | `const_uint8_t_ptr_ptr` | Pointer to location to receive pointer to character data |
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

**Call shape [`parserutils_inputstream_peek_slow`](../text.lm2#L10532):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
```

<details>
<summary>Details from the library documentation</summary>

Look at the character in the stream that starts at
offset bytes from the cursor (slow version)

</details>

**C implementation:** [inputstream.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-232)

Source: [inputstream.c:211](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L211) · [inputstream.h:65](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L65) · [inputstream.h:66](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L66)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_peek_slow](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L66)


<a id="method-capi_b4999d551a756095"></a>
## `parserutils_inputstream_read_charset`

Read the document charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Input stream to query |
| `source` | `@uint32_t` | Pointer to location to receive charset source identifier |

**LMX result type:** `const_char_ptr`.

```c
const char * parserutils_inputstream_read_charset ( parserutils_inputstream * stream , uint32_t * source )
```

**Result:** Pointer to charset name (constant; do not free)

**Call shape [`parserutils_inputstream_read_charset`](../text.lm2#L10482):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
```

<details>
<summary>Details from the library documentation</summary>

Read the source charset of the input stream

</details>

**C implementation:** [inputstream.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-292)

Source: [inputstream.c:285](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L285) · [inputstream.h:171](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L171) · [inputstream.h:172](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L172)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_read_charset](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L172)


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

**Call shape [`parserutils_stack_create`](../text.lm2#L10604):**

```lm2
text\unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
```

**C implementation:** [stack.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-35)

Source: [stack.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L25) · [stack.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L24)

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

**Call shape [`parserutils_stack_destroy`](../text.lm2#L10821):**

```lm2
text\unicode\libparserutils\parserutils_stack_destroy(input_stack)
```

**C implementation:** [stack.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-69)

Source: [stack.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L63) · [stack.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L26)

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

**Call shape [`parserutils_stack_get_current`](../text.lm2#L10832):**

```lm2
text\unicode\libparserutils\parserutils_stack_get_current(input_stack)
```

**C implementation:** [stack.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-151)

Source: [stack.c:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L145) · [stack.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L32)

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

**Call shape [`parserutils_stack_pop`](../text.lm2#L10560):**

```lm2
text\unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
```

**C implementation:** [stack.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-126)

Source: [stack.c:119](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L119) · [stack.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L30)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_8ab6e302a470f631"></a>
## `parserutils_stack_push`

Push an item onto the stack

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@parserutils_stack` | The stack to push onto |
| `item` | `const_void_ptr` | The item to push |

**LMX result type:** `parserutils_error`.

```c
parserutils_error parserutils_stack_push ( parserutils_stack * stack , const void * item )
```

**Result:** PARSERUTILS_OK on success, appropriate error otherwise

**Call shape [`parserutils_stack_push`](../text.lm2#L10546):**

```lm2
text\unicode\libparserutils\parserutils_stack_push(input_stack input_item)
```

**C implementation:** [stack.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-87)

Source: [stack.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L80) · [stack.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L28)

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

**Call shape [`parserutils_vector_append`](../text.lm2#L10574):**

```lm2
text\unicode\libparserutils\parserutils_vector_append(input_vector input_item)
```

**C implementation:** [vector.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-87)

Source: [vector.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L80) · [vector.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)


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

**Call shape [`parserutils_vector_clear`](../text.lm2#L10844):**

```lm2
text\unicode\libparserutils\parserutils_vector_clear(input_vector)
```

**C implementation:** [vector.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-136)

Source: [vector.c:130](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L130) · [vector.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_clear](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)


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

**Call shape [`parserutils_vector_create`](../text.lm2#L10620):**

```lm2
text\unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
```

**C implementation:** [vector.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-35)

Source: [vector.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L25) · [vector.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)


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

**Call shape [`parserutils_vector_destroy`](../text.lm2#L10851):**

```lm2
text\unicode\libparserutils\parserutils_vector_destroy(input_vector)
```

**C implementation:** [vector.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-69)

Source: [vector.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L63) · [vector.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)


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

**Call shape [`parserutils_vector_get_length`](../text.lm2#L10588):**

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

Source: [vector.c:168](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L168) · [vector.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_get_length](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)


<a id="method-capi_0682add936719ca5"></a>
## `parserutils_vector_iterate`

Iterate over a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@const_parserutils_vector` | The vector to iterate over |
| `ctx` | `@int32_t` | Pointer to an integer for the iterator to use as context. |

**LMX result type:** `const_void_ptr`.

```c
const void * parserutils_vector_iterate ( const parserutils_vector * vector , int32_t * ctx )
```

**Result:** Pointer to current item, or NULL if no more

**Call shape [`parserutils_vector_iterate`](../text.lm2#L10326):**

```lm2
text\unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
```

<a id="worked-capi_0682add936719ca5"></a>
**LMX example · `parserutils_vector_iterate`**

Save the address returned by `parserutils_vector_iterate` and check it before accessing the data.

```lm2
const_void_ptr: address text\unicode\libparserutils\parserutils_vector_iterate(vector ctx)
int: hasAddress address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

note: The value pointed to by `ctx` must be zero to begin the iteration.

</details>

**C implementation:** [vector.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-198)

Source: [vector.c:189](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L189) · [vector.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_iterate](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)


<a id="method-capi_ab370ec5422c0da5"></a>
## `parserutils_vector_peek`

Peek at an item in a vector

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vector` | `@const_parserutils_vector` | The vector to iterate over |
| `ctx` | `int32_t` | Integer for the iterator to use as context. |

**LMX result type:** `const_void_ptr`.

```c
const void * parserutils_vector_peek ( const parserutils_vector * vector , int32_t ctx )
```

**Result:** Pointer to item, or NULL if no more

**Call shape [`parserutils_vector_peek`](../text.lm2#L10312):**

```lm2
text\unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
```

**C implementation:** [vector.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-223)

Source: [vector.c:216](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L216) · [vector.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_peek](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)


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

**Call shape [`parserutils_vector_remove_last`](../text.lm2#L10858):**

```lm2
text\unicode\libparserutils\parserutils_vector_remove_last(input_vector)
```

**C implementation:** [vector.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-155)

Source: [vector.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L149) · [vector.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_remove_last](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)
