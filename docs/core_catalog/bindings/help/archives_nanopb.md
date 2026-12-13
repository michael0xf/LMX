# archives:nanopb — method reference

Pinned source version: `nanopb-0.4.9.3`. License: Zlib.

<a id="example"></a>
## LMX example · `pb_encode_varint`

Encode counter 150 as a Protocol Buffers variable-length integer. Create `stream` over two writable bytes with `pb_ostream_from_buffer`.

```lm2
WriteCounter:
    @document\binary\nanopb\pb_ostream_t: stream
    return: native_bool
    run:
        uint64_t: counter := 150
        return: document\binary\nanopb\pb_encode_varint(stream counter)
```

On success the buffer contains hexadecimal `96 01`. The high bit of the first byte signals that another byte follows.

[`pb_encode_varint`](#method-capi_c147d1fb808842eb)

## Practical examples

- [Encode a Protocol Buffers field explicitly](#scenario-more_data_nanopb_varint)

## Function examples

[`pb_decode_bool`](#worked-capi_d09f8c7bad46bb3c) · [`pb_skip_field`](#worked-capi_ce05218773a74065) · [`pb_validate_utf8`](#worked-capi_a91b7bd7b30e865e)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_1695c2b640333caa"></a>
## `pb_close_string_substream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `substream` | `@pb_istream_t` | Length-limited input substream whose unread bytes are skipped and whose state is returned to the parent. † |

**LMX result type:** `native_bool`.

```c
bool pb_close_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

**Native result:** `bool`.

**Call shape [`pb_close_string_substream`](../document.lm2#L8562):**

```lm2
document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
```

**C implementation:** [pb_decode.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-386)

Source: [pb_decode.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-210) · [LMX adapter: document.lm2:8554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:210 (nanopb: pb_close_string_substream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-210) · [LMX adapter: document.lm2:8554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8554)


<a id="method-capi_eacca447bf380600"></a>
## `pb_decode`

Decode a single protocol buffers message from input stream into a C structure. Returns true on success, false on any failure. The actual struct pointed to by dest must match the description in fields. Callback fields of the destination structure must be initialized by caller. All other fields will be initialized by this function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `dest_struct` | `@` | C message structure to populate according to fields; callback fields must already be initialized. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct )
```

**Native result:** `bool`.

**Call shape [`pb_decode`](../document.lm2#L8094):**

```lm2
document\binary\nanopb\pb_decode(input_stream input_fields input_dest_struct)
```

<details>
<summary>Details from the library documentation</summary>

Example usage:
MyMessage msg = {};
uint8_t buffer[64];
pb_istream_t stream;

// ... read some data into buffer ...

stream = pb_istream_from_buffer(buffer, count);
pb_decode(&stream, MyMessage_fields, &msg);

</details>

**C implementation:** [pb_decode.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1280)

Source: [pb_decode.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-81) · [LMX adapter: document.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8079) · [pb_decode.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-97) · [LMX adapter: document.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8079)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:97 (nanopb: pb_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-97) · [LMX adapter: document.lm2:8079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8079)


<a id="method-capi_d09f8c7bad46bb3c"></a>
## `pb_decode_bool`

Decode a bool value in varint format.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@native_bool` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_bool ( pb_istream_t * stream , bool * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_bool`](../document.lm2#L8157):**

```lm2
document\binary\nanopb\pb_decode_bool(input_stream input_dest)
```

<a id="worked-capi_d09f8c7bad46bb3c"></a>
**LMX example · `pb_decode_bool`**

Record the answer from `pb_decode_bool` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\nanopb\pb_decode_bool(stream dest)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

Field decoders

</details>

**C implementation:** [pb_decode.c:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1450)

Source: [pb_decode.c:1448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1448) · [pb_decode.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-182) · [LMX adapter: document.lm2:8148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8148) · [pb_decode.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-183) · [LMX adapter: document.lm2:8148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:183 (nanopb: pb_decode_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-183) · [LMX adapter: document.lm2:8148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8148)


<a id="method-capi_ec49aebf299e2229"></a>
## `pb_decode_double_as_float`

Decode a double value into float variable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@float` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_double_as_float`](../document.lm2#L8129):**

```lm2
document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
```

**C implementation:** [pb_decode.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1767)

Source: [pb_decode.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-204) · [LMX adapter: document.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8120) · [pb_decode.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-205) · [LMX adapter: document.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8120)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:205 (nanopb: pb_decode_double_as_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-205) · [LMX adapter: document.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8120)


<a id="method-capi_fa118257211c9d67"></a>
## `pb_decode_ex`

Extended version of pb_decode, with several options to control the decoding process:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `dest_struct` | `@` | C message structure to populate according to fields; callback fields must already be initialized. † |
| `flags` | `uint` | PB_DECODE_* options controlling initialization, length-delimited framing, and null-terminated messages. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_ex ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct , unsigned int flags )
```

**Native result:** `bool`.

**Call shape [`pb_decode_ex`](../document.lm2#L8115):**

```lm2
document\binary\nanopb\pb_decode_ex(input_stream input_fields input_dest_struct input_flags)
```

<details>
<summary>Details from the library documentation</summary>

PB_DECODE_NOINIT:         Do not initialize the fields to default values.
This is slightly faster if you do not need the default
values and instead initialize the structure to 0 using
e.g. memset(). This can also be used for merging two
messages, i.e. combine already existing data with new
values.

PB_DECODE_DELIMITED:      Input message starts with the message size as varint.
Corresponds to parseDelimitedFrom() in Google's
protobuf API.

PB_DECODE_NULLTERMINATED: Stop reading when field tag is read as 0. This allows
reading null terminated messages.
NOTE: Until nanopb-0.4.0, pb_decode() also allows
null-termination. This behaviour is not supported in
most other protobuf implementations, so PB_DECODE_DELIMITED
is a better option for compatibility.

Multiple flags can be combined with bitwise or (| operator)

</details>

**C implementation:** [pb_decode.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1252)

Source: [pb_decode.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-99) · [LMX adapter: document.lm2:8099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8099) · [pb_decode.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-125) · [LMX adapter: document.lm2:8099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8099)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:125 (nanopb: pb_decode_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-125) · [LMX adapter: document.lm2:8099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8099)


<a id="method-capi_442a0972c3731f98"></a>
## `pb_decode_fixed32`

Decode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_fixed32`](../document.lm2#L8066):**

```lm2
document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
```

**C implementation:** [pb_decode.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1474)

Source: [pb_decode.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-193) · [LMX adapter: document.lm2:8057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8057) · [pb_decode.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-195) · [LMX adapter: document.lm2:8057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8057)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:195 (nanopb: pb_decode_fixed32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-195) · [LMX adapter: document.lm2:8057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8057)


<a id="method-capi_840a79ecd2f52735"></a>
## `pb_decode_fixed64`

Decode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_fixed64`](../document.lm2#L8074):**

```lm2
document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
```

**C implementation:** [pb_decode.c:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1497)

Source: [pb_decode.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-198) · [LMX adapter: document.lm2:8057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8057) · [pb_decode.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-200) · [LMX adapter: document.lm2:8057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8057)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:200 (nanopb: pb_decode_fixed64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-200) · [LMX adapter: document.lm2:8057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8057)


<a id="method-capi_d9aadb871499d889"></a>
## `pb_decode_svarint`

Decode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@int64_t` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_svarint`](../document.lm2#L8143):**

```lm2
document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
```

**C implementation:** [pb_decode.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1460)

Source: [pb_decode.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-185) · [LMX adapter: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8134) · [pb_decode.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-188) · [LMX adapter: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8134)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:188 (nanopb: pb_decode_svarint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-188) · [LMX adapter: document.lm2:8134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8134)


<a id="method-capi_bc02e1b443fd3ecf"></a>
## `pb_decode_tag`

Decode the tag for the next field in the stream. Gives the wire type and field tag. At end of the message, returns false and sets eof to true.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `wire_type` | `@pb_wire_type_t` | Receives the Protobuf wire type decoded from the field tag. † |
| `tag` | `@uint32_t` | Receives the decoded Protobuf field number. † |
| `eof` | `@native_bool` | Set when reading stops at the end of the message rather than at a field. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_tag ( pb_istream_t * stream , pb_wire_type_t * wire_type , uint32_t * tag , bool * eof )
```

**Native result:** `bool`.

**Call shape [`pb_decode_tag`](../document.lm2#L8207):**

```lm2
document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
```

**C implementation:** [pb_decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-294)

Source: [pb_decode.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-163) · [LMX adapter: document.lm2:8193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8193) · [pb_decode.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-165) · [LMX adapter: document.lm2:8193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8193)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:165 (nanopb: pb_decode_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-165) · [LMX adapter: document.lm2:8193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8193)


<a id="method-capi_d4b0434a59cbbe38"></a>
## `pb_decode_varint`

Decode an integer in the varint format. This works for enum, int32, int64, uint32 and uint64 field types.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@uint64_t` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_varint`](../document.lm2#L8235):**

```lm2
document\binary\nanopb\pb_decode_varint(input_stream input_dest)
```

**C implementation:** [pb_decode.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-246)

Source: [pb_decode.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-170) · [LMX adapter: document.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8226) · [pb_decode.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-173) · [LMX adapter: document.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8226)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:173 (nanopb: pb_decode_varint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-173) · [LMX adapter: document.lm2:8226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8226)


<a id="method-capi_332269acbc6c4581"></a>
## `pb_decode_varint32`

Decode an integer in the varint format. This works for enum, int32, and uint32 field types.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@uint32_t` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )
```

**Native result:** `bool`.

**Call shape [`pb_decode_varint32`](../document.lm2#L8221):**

```lm2
document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
```

**C implementation:** [pb_decode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-240)

Source: [pb_decode.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-178) · [LMX adapter: document.lm2:8212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8212) · [pb_decode.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-180) · [LMX adapter: document.lm2:8212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:180 (nanopb: pb_decode_varint32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-180) · [LMX adapter: document.lm2:8212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8212)


<a id="method-capi_3eab66be499737ff"></a>
## `pb_default_field_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `istream` | `@pb_istream_t` | Input stream when decoding a callback field; null for encoding. † |
| `ostream` | `@pb_ostream_t` | Output stream when encoding a callback field; null for decoding. † |
| `field` | `const: @pb_field_t` | Current field descriptor used to locate and invoke its stored callback. † |

**LMX result type:** `native_bool`.

```c
extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )
```

**Native result:** `bool`.

**Call shape [`pb_default_field_callback`](../document.lm2#L8188):**

```lm2
document\binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
```

**C implementation:** [pb_common.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-300)

Source: [pb.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb.h&lang=en#line-438) · [LMX adapter: document.lm2:8179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8179)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb](https://github.com/nanopb/nanopb)


<a id="method-capi_33f10b4ea11fed0d"></a>
## `pb_encode`

Encode a single protocol buffers message from C structure into a stream. Returns true on success, false on any failure. The actual struct pointed to by src_struct must match the description in fields. All required fields in the struct are assumed to have been filled in.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const: @` | Initialized C message structure matching fields, whose field values are encoded or measured. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

**Native result:** `bool`.

**Call shape [`pb_encode`](../document.lm2#L8369):**

```lm2
document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
```

<details>
<summary>Details from the library documentation</summary>

Example usage:
MyMessage msg = {};
uint8_t buffer[64];
pb_ostream_t stream;

msg.field1 = 42;
stream = pb_ostream_from_buffer(buffer, sizeof(buffer));
pb_encode(&stream, MyMessage_fields, &msg);

******************
Encode all fields *
*******************

</details>

**C implementation:** [pb_encode.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-521)

Source: [pb_encode.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-517) · [pb_encode.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-63) · [LMX adapter: document.lm2:8354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354) · [pb_encode.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-77) · [LMX adapter: document.lm2:8354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:77 (nanopb: pb_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-77) · [LMX adapter: document.lm2:8354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)


<a id="method-capi_fd5681b3d8d2645f"></a>
## `pb_encode_ex`

Extended version of pb_encode, with several options to control the encoding process:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const: @` | Initialized C message structure matching fields, whose field values are encoded or measured. † |
| `flags` | `uint` | PB_ENCODE_* options for a length prefix or a trailing zero byte. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_ex ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct , unsigned int flags )
```

**Native result:** `bool`.

**Call shape [`pb_encode_ex`](../document.lm2#L8402):**

```lm2
document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
```

<details>
<summary>Details from the library documentation</summary>

PB_ENCODE_DELIMITED:      Prepend the length of message as a varint.
Corresponds to writeDelimitedTo() in Google's
protobuf API.

PB_ENCODE_NULLTERMINATED: Append a null byte to the message for termination.
NOTE: This behaviour is not supported in most other
protobuf implementations, so PB_ENCODE_DELIMITED
is a better option for compatibility.

</details>

**C implementation:** [pb_encode.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-545)

Source: [pb_encode.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-79) · [LMX adapter: document.lm2:8387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8387) · [pb_encode.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-93) · [LMX adapter: document.lm2:8387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8387)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:93 (nanopb: pb_encode_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-93) · [LMX adapter: document.lm2:8387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8387)


<a id="method-capi_21725e27a32d82e2"></a>
## `pb_encode_fixed32`

Encode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `const: @` | Address of the four-byte C value encoded as fixed32, sfixed32, or float. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )
```

**Native result:** `bool`.

**Call shape [`pb_encode_fixed32`](../document.lm2#L8249):**

```lm2
document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
```

**C implementation:** [pb_encode.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-646)

Source: [pb_encode.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-168) · [LMX adapter: document.lm2:8240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240) · [pb_encode.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-170) · [LMX adapter: document.lm2:8240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:170 (nanopb: pb_encode_fixed32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-170) · [LMX adapter: document.lm2:8240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)


<a id="method-capi_88816a066ece8c87"></a>
## `pb_encode_fixed64`

Encode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `const: @` | Address of the eight-byte C value encoded as fixed64, sfixed64, or double. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )
```

**Native result:** `bool`.

**Call shape [`pb_encode_fixed64`](../document.lm2#L8257):**

```lm2
document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
```

**C implementation:** [pb_encode.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-663)

Source: [pb_encode.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-173) · [LMX adapter: document.lm2:8240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240) · [pb_encode.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-175) · [LMX adapter: document.lm2:8240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:175 (nanopb: pb_encode_fixed64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-175) · [LMX adapter: document.lm2:8240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8240)


<a id="method-capi_4d8e57d91903814f"></a>
## `pb_encode_float_as_double`

Encode a float value so that it appears like a double in the encoded message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `float` | Scalar value to encode using the selected Protobuf numeric representation. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )
```

**Native result:** `bool`.

**Call shape [`pb_encode_float_as_double`](../document.lm2#L8271):**

```lm2
document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
```

**C implementation:** [pb_encode.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-964)

Source: [pb_encode.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-179) · [LMX adapter: document.lm2:8262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8262) · [pb_encode.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-181) · [LMX adapter: document.lm2:8262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8262)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:181 (nanopb: pb_encode_float_as_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-181) · [LMX adapter: document.lm2:8262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8262)


<a id="method-capi_485f0b4ddeac7324"></a>
## `pb_encode_string`

Encode a string or bytes type field. For strings, pass strlen(s) as size.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `buffer` | `const: @pb_byte_t` | String or bytes-field payload to encode after its length. † |
| `size` | `size_t` | Payload length in bytes; a C-string terminator is not encoded. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )
```

**Native result:** `bool`.

**Call shape [`pb_encode_string`](../document.lm2#L8334):**

```lm2
document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
```

**C implementation:** [pb_encode.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-725)

Source: [pb_encode.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-165) · [LMX adapter: document.lm2:8323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8323) · [pb_encode.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-166) · [LMX adapter: document.lm2:8323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8323)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:166 (nanopb: pb_encode_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-166) · [LMX adapter: document.lm2:8323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8323)


<a id="method-capi_59ee3ef668f7aa1b"></a>
## `pb_encode_submessage`

Encode a submessage field. You need to pass the pb_field_t array and pointer to struct, just like with pb_encode(). This internally encodes the submessage twice, first to calculate message size and then to actually write it out.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const: @` | Initialized C message structure matching fields, whose field values are encoded or measured. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

**Native result:** `bool`.

**Call shape [`pb_encode_submessage`](../document.lm2#L8382):**

```lm2
document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
```

**C implementation:** [pb_encode.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-733)

Source: [pb_encode.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-184) · [LMX adapter: document.lm2:8354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354) · [pb_encode.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-189) · [LMX adapter: document.lm2:8354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:189 (nanopb: pb_encode_submessage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-189) · [LMX adapter: document.lm2:8354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8354)


<a id="method-capi_80b46ca6f04d3e98"></a>
## `pb_encode_svarint`

Encode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `int64_t` | Scalar value to encode using the selected Protobuf numeric representation. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )
```

**Native result:** `bool`.

**Call shape [`pb_encode_svarint`](../document.lm2#L8285):**

```lm2
document\binary\nanopb\pb_encode_svarint(input_stream input_value)
```

**C implementation:** [pb_encode.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-634)

Source: [pb_encode.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-157) · [LMX adapter: document.lm2:8276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8276) · [pb_encode.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-160) · [LMX adapter: document.lm2:8276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8276)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:160 (nanopb: pb_encode_svarint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-160) · [LMX adapter: document.lm2:8276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8276)


<a id="method-capi_a54e4a7cd9436da1"></a>
## `pb_encode_tag`

Encode field header by manually specifying wire type. You need to use this if you want to write out packed arrays from a callback field.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `wiretype` | `pb_wire_type_t` | Protobuf wire type encoded in the field header. † |
| `field_number` | `uint32_t` | Protobuf field number encoded in the tag. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_tag ( pb_ostream_t * stream , pb_wire_type_t wiretype , uint32_t field_number )
```

**Native result:** `bool`.

**Call shape [`pb_encode_tag`](../document.lm2#L8302):**

```lm2
document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
```

**C implementation:** [pb_encode.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-684)

Source: [pb_encode.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-145) · [LMX adapter: document.lm2:8290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8290) · [pb_encode.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-147) · [LMX adapter: document.lm2:8290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8290)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:147 (nanopb: pb_encode_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-147) · [LMX adapter: document.lm2:8290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8290)

<a id="scenario-more_data_nanopb_varint"></a>
**Encode a Protocol Buffers field explicitly**

Build one field with field number 1 and integer value 150. Its tag describes the field number and encoding, while varint uses a variable byte count for small integers.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/archives_nanopb.lm2"

NanopbVarint:
    return: int
    run:
        [16]uint8_t: bytes
        document\binary\nanopb\pb_ostream_t: output := document\binary\pb_ostream_from_buffer(@bytes[0], 16)
        document\binary\nanopb\pb_istream_t: input
        document\binary\nanopb\pb_wire_type_t: wire
        uint32_t: field
        uint64_t: value
        native_bool: eof
        Standard\assert(document\binary\pb_encode_tag(@output, NanopbNative\PB_WT_VARINT(), 1))
        Standard\assert(document\binary\pb_encode_varint(@output, 150))
        Standard\assert(output\bytes_written = 3 && bytes[0] = 8 && bytes[1] = 150 && bytes[2] = 1)
        input := document\binary\pb_istream_from_buffer(@bytes[0], output\bytes_written)
        Standard\assert(document\binary\pb_decode_tag(@input, @wire, @field, @eof))
        Standard\assert(!eof && wire = NanopbNative\PB_WT_VARINT() && field = 1)
        Standard\assert(document\binary\pb_decode_varint(@input, @value))
        Standard\assert(value = 150 && input\bytes_left = 0)
        Standard\puts("field 1: 150; encoded bytes: 3")
        return: 0
```

The exact bytes are 08 96 01; decoding recovers the tag and value 150 and consumes the input. Both streams borrow the caller’s buffer.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nanopb_varint.lm3&lang=en&ref=main#line-1)


<a id="method-capi_cc645e2bce8325eb"></a>
## `pb_encode_tag_for_field`

Encode field header based on type and field number defined in the field structure. Call this from the callback before writing out field contents.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `field` | `const: @pb_field_iter_t` | Field iterator whose current field supplies the number and type for the tag. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )
```

**Native result:** `bool`.

**Call shape [`pb_encode_tag_for_field`](../document.lm2#L8349):**

```lm2
document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
```

**C implementation:** [pb_encode.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-690)

Source: [pb_encode.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-141) · [LMX adapter: document.lm2:8339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8339) · [pb_encode.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-143) · [LMX adapter: document.lm2:8339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8339)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:143 (nanopb: pb_encode_tag_for_field)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-143) · [LMX adapter: document.lm2:8339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8339)


<a id="method-capi_c147d1fb808842eb"></a>
## `pb_encode_varint`

Encode an integer in the varint format. This works for bool, enum, int32, int64, uint32 and uint64 field types.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `uint64_t` | Scalar value to encode using the selected Protobuf numeric representation. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )
```

**Native result:** `bool`.

**Call shape [`pb_encode_varint`](../document.lm2#L8416):**

```lm2
document\binary\nanopb\pb_encode_varint(input_stream input_value)
```

**C implementation:** [pb_encode.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-616)

Source: [pb_encode.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-149) · [LMX adapter: document.lm2:8407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8407) · [pb_encode.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-152) · [LMX adapter: document.lm2:8407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8407)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:152 (nanopb: pb_encode_varint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-152) · [LMX adapter: document.lm2:8407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8407)


<a id="method-capi_eb471c4867fb7323"></a>
## `pb_field_iter_begin`

Initialize the field iterator structure to beginning. Returns false if the message type is empty.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `desc` | `const: @pb_msgdesc_t` | Generated descriptor of the message whose fields will be traversed. † |
| `message` | `@` | C message instance whose field storage is associated with the iterator. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin`](../document.lm2#L8009):**

```lm2
document\binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
```

**C implementation:** [pb_common.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-156)

Source: [pb_common.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-14) · [LMX adapter: document.lm2:7998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7998) · [pb_common.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-16) · [LMX adapter: document.lm2:7998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7998)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:16 (nanopb: pb_field_iter_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-16) · [LMX adapter: document.lm2:7998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7998)


<a id="method-capi_b893e321c12cd883"></a>
## `pb_field_iter_begin_const`

Same as pb_field_iter_begin(), but for const message pointer. Note that the pointers in pb_field_iter_t will be non-const but shouldn't be written to when using these functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `desc` | `const: @pb_msgdesc_t` | Generated descriptor of the message whose fields will be traversed. † |
| `message` | `const: @` | C message instance whose field storage is associated with the iterator. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin_const`](../document.lm2#L7993):**

```lm2
document\binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
```

**C implementation:** [pb_common.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-290)

Source: [pb_common.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-21) · [LMX adapter: document.lm2:7981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7981) · [pb_common.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-24) · [LMX adapter: document.lm2:7981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7981)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:24 (nanopb: pb_field_iter_begin_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-24) · [LMX adapter: document.lm2:7981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7981)


<a id="method-capi_578b259e10b59f75"></a>
## `pb_field_iter_begin_extension`

Get a field iterator for extension field.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `extension` | `@pb_extension_t` | Extension record containing its descriptor, destination data, and linked extension state. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin_extension`](../document.lm2#L8024):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
```

**C implementation:** [pb_common.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-166)

Source: [pb_common.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-18) · [LMX adapter: document.lm2:8014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8014) · [pb_common.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-19) · [LMX adapter: document.lm2:8014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8014)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:19 (nanopb: pb_field_iter_begin_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-19) · [LMX adapter: document.lm2:8014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8014)


<a id="method-capi_3eb6e85baedeaa3d"></a>
## `pb_field_iter_begin_extension_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `extension` | `const: @pb_extension_t` | Extension record containing its descriptor, destination data, and linked extension state. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin_extension_const`](../document.lm2#L7976):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
```

**C implementation:** [pb_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-295)

Source: [pb_common.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-25) · [LMX adapter: document.lm2:7967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7967)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:25 (nanopb: pb_field_iter_begin_extension_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-25) · [LMX adapter: document.lm2:7967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7967)


<a id="method-capi_9b9ee467dc069452"></a>
## `pb_field_iter_find`

Advance the iterator until it points at a field with the given tag. Returns false if no such field exists.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `tag` | `uint32_t` | Protobuf field number to locate in the message descriptor. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_find`](../document.lm2#L8038):**

```lm2
document\binary\nanopb\pb_field_iter_find(input_iter input_tag)
```

**C implementation:** [pb_common.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-195)

Source: [pb_common.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-31) · [LMX adapter: document.lm2:8029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8029) · [pb_common.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-33) · [LMX adapter: document.lm2:8029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8029)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:33 (nanopb: pb_field_iter_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-33) · [LMX adapter: document.lm2:8029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8029)


<a id="method-capi_0ce51e3e884ffe94"></a>
## `pb_field_iter_find_extension`

Find a field with type PB_LTYPE_EXTENSION, or return false if not found. There can be only one extension range field per message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_find_extension ( pb_field_iter_t * iter )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_find_extension`](../document.lm2#L8542):**

```lm2
document\binary\nanopb\pb_field_iter_find_extension(input_iter)
```

**C implementation:** [pb_common.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-246)

Source: [pb_common.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-35) · [LMX adapter: document.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8534) · [pb_common.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-37) · [LMX adapter: document.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:37 (nanopb: pb_field_iter_find_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-37) · [LMX adapter: document.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8534)


<a id="method-capi_b1fbdf1349b110c0"></a>
## `pb_field_iter_next`

Advance the iterator to the next field. Returns false when the iterator wraps back to the first field.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_next ( pb_field_iter_t * iter )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_next`](../document.lm2#L8549):**

```lm2
document\binary\nanopb\pb_field_iter_next(input_iter)
```

**C implementation:** [pb_common.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-188)

Source: [pb_common.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-27) · [LMX adapter: document.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8534) · [pb_common.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-29) · [LMX adapter: document.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8534)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:29 (nanopb: pb_field_iter_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-29) · [LMX adapter: document.lm2:8534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8534)


<a id="method-capi_2c2de848b28f8979"></a>
## `pb_get_encoded_size`

Encode the message to get the size of the encoded data, but do not store the data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `@size_t` | Receives the byte length that encoding the supplied message would produce. † |
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const: @` | Initialized C message structure matching fields, whose field values are encoded or measured. † |

**LMX result type:** `native_bool`.

```c
bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )
```

**Native result:** `bool`.

**Call shape [`pb_get_encoded_size`](../document.lm2#L8433):**

```lm2
document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
```

**C implementation:** [pb_encode.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-566)

Source: [pb_encode.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-99) · [LMX adapter: document.lm2:8421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8421) · [pb_encode.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-101) · [LMX adapter: document.lm2:8421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8421)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:101 (nanopb: pb_get_encoded_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-101) · [LMX adapter: document.lm2:8421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8421)


<a id="method-capi_749724f6a09cbfc0"></a>
## `pb_istream_from_buffer`

Create an input stream for reading from a memory buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @pb_byte_t` | Encoded message bytes backing the input stream. † |
| `msglen` | `size_t` | Actual encoded message length in bytes, not the allocation capacity. † |

**LMX result type:** `pb_istream_t`.

```c
pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )
```

**Native result:** `pb_istream_t`.

**Call shape [`pb_istream_from_buffer`](../document.lm2#L7933):**

```lm2
document\binary\nanopb\pb_istream_from_buffer(input_buf input_msglen)
```

<details>
<summary>Details from the library documentation</summary>

msglen should be the actual length of the message, not the full size of
allocated buffer.

Alternatively, you can use a custom stream that reads directly from e.g.
a file or a network socket.

</details>

**C implementation:** [pb_decode.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-143)

Source: [pb_decode.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-143) · [LMX adapter: document.lm2:7925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7925) · [pb_decode.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-151) · [LMX adapter: document.lm2:7925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7925)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:151 (nanopb: pb_istream_from_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-151) · [LMX adapter: document.lm2:7925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7925)


<a id="method-capi_310818ad93097060"></a>
## `pb_make_string_substream`

Make a limited-length substream for reading a PB_WT_STRING field.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `substream` | `@pb_istream_t` | Receives a length-limited input view of the next length-delimited payload. † |

**LMX result type:** `native_bool`.

```c
bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

**Native result:** `bool`.

**Call shape [`pb_make_string_substream`](../document.lm2#L8570):**

```lm2
document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
```

<details>
<summary>Details from the library documentation</summary>

Decode string length from stream and return a substream with limited length.
Remember to close the substream using pb_close_string_substream().

</details>

**C implementation:** [pb_decode.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-365)

Source: [pb_decode.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-362) · [pb_decode.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-208) · [LMX adapter: document.lm2:8554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8554) · [pb_decode.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-209) · [LMX adapter: document.lm2:8554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:209 (nanopb: pb_make_string_substream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-209) · [LMX adapter: document.lm2:8554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8554)


<a id="method-capi_8176051447849d37"></a>
## `pb_ostream_from_buffer`

Create an output stream for writing into a memory buffer. The number of bytes written can be found in stream.bytes_written after encoding the message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@pb_byte_t` | Writable byte buffer receiving encoded message data. † |
| `bufsize` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `pb_ostream_t`.

```c
pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )
```

**Native result:** `pb_ostream_t`.

**Call shape [`pb_ostream_from_buffer`](../document.lm2#L7962):**

```lm2
document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

Alternatively, you can use a custom stream that writes directly to e.g.
a file or a network socket.

</details>

**C implementation:** [pb_encode.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-72)

Source: [pb_encode.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-107) · [LMX adapter: document.lm2:7953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7953) · [pb_encode.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-114) · [LMX adapter: document.lm2:7953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7953)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:114 (nanopb: pb_ostream_from_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-114) · [LMX adapter: document.lm2:7953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7953)


<a id="method-capi_82670cb00e26698b"></a>
## `pb_read`

Function to read from a pb_istream_t. You can use this if you need to read some custom header data, or to read data in field callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `buf` | `@pb_byte_t` | Destination for input bytes; a null buffer requests skipping the bytes. † |
| `count` | `size_t` | Number of bytes to transfer through the stream. † |

**LMX result type:** `native_bool`.

```c
bool pb_read ( pb_istream_t * stream , pb_byte_t * buf , size_t count )
```

**Native result:** `bool`.

**Call shape [`pb_read`](../document.lm2#L8174):**

```lm2
document\binary\nanopb\pb_read(input_stream input_buf input_count)
```

**C implementation:** [pb_decode.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-82)

Source: [pb_decode.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-153) · [LMX adapter: document.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8162) · [pb_decode.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-156) · [LMX adapter: document.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8162)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:156 (nanopb: pb_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-156) · [LMX adapter: document.lm2:8162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8162)


<a id="method-capi_e214601120be9049"></a>
## `pb_release`

Release any allocated pointer fields. If you use dynamic allocation, you should call this for any successfully decoded message when you are done with it. If pb_decode() returns with an error, the message is already released.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fields` | `const: @pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `dest_struct` | `@` | Decoded C message structure whose dynamically allocated pointer fields are released. † |

```c
void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )
```

**Native result:** `void`.

**Call shape [`pb_release`](../document.lm2#L7948):**

```lm2
document\binary\nanopb\pb_release(input_fields input_dest_struct)
```

**C implementation — source variants:** [pb_decode.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1424) · [pb_decode.c:1440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1440)

Source: [pb_decode.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-133) · [LMX adapter: document.lm2:7938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7938) · [pb_decode.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-137) · [LMX adapter: document.lm2:7938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7938)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:137 (nanopb: pb_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-137) · [LMX adapter: document.lm2:7938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7938)


<a id="method-capi_ce05218773a74065"></a>
## `pb_skip_field`

Skip the field payload data, given the wire type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `wire_type` | `pb_wire_type_t` | Wire type of the field payload to skip, already obtained from its tag. † |

**LMX result type:** `native_bool`.

```c
bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )
```

**Native result:** `bool`.

**Call shape [`pb_skip_field`](../document.lm2#L8052):**

```lm2
document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
```

<a id="worked-capi_ce05218773a74065"></a>
**LMX example · `pb_skip_field`**

Record the answer from `pb_skip_field` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\nanopb\pb_skip_field(stream wire_type)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [pb_decode.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-311)

Source: [pb_decode.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-167) · [LMX adapter: document.lm2:8043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8043) · [pb_decode.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-168) · [LMX adapter: document.lm2:8043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8043)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:168 (nanopb: pb_skip_field)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-168) · [LMX adapter: document.lm2:8043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8043)


<a id="method-capi_a91b7bd7b30e865e"></a>
## `pb_validate_utf8`

Validate UTF-8 text string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated UTF-8 byte string whose encoding is checked. † |

**LMX result type:** `native_bool`.

```c
bool pb_validate_utf8 ( const char * s )
```

**Native result:** `bool`.

**Call shape [`pb_validate_utf8`](../document.lm2#L7920):**

```lm2
document\binary\nanopb\pb_validate_utf8(input_s)
```

<a id="worked-capi_a91b7bd7b30e865e"></a>
**LMX example · `pb_validate_utf8`**

Record the answer from `pb_validate_utf8` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\nanopb\pb_validate_utf8(s)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [pb_common.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-334)

Source: [pb_common.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-40) · [LMX adapter: document.lm2:7914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7914) · [pb_common.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-41) · [LMX adapter: document.lm2:7914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_common.h:41 (nanopb: pb_validate_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-41) · [LMX adapter: document.lm2:7914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7914)


<a id="method-capi_7cbc287123f968c0"></a>
## `pb_write`

Function to write into a pb_ostream_t stream. You can use this if you need to append or prepend some custom headers to the message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `buf` | `const: @pb_byte_t` | Source bytes to append to the output stream. † |
| `count` | `size_t` | Number of bytes to transfer through the stream. † |

**LMX result type:** `native_bool`.

```c
bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )
```

**Native result:** `bool`.

**Call shape [`pb_write`](../document.lm2#L8319):**

```lm2
document\binary\nanopb\pb_write(input_stream input_buf input_count)
```

**C implementation:** [pb_encode.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-93)

Source: [pb_encode.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-131) · [LMX adapter: document.lm2:8307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8307) · [pb_encode.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-134) · [LMX adapter: document.lm2:8307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8307)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_encode.h:134 (nanopb: pb_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.h&lang=en#line-134) · [LMX adapter: document.lm2:8307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8307)
