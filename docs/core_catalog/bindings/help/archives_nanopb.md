# archives:nanopb — method reference

Pinned source version: `nanopb-0.4.9.3`. License: Zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`pb_close_string_substream`](../document.lm2#L8214):**

```lm2
document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-386)

Source: [pb_decode.h:210](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_close_string_substream](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)


<a id="method-capi_eacca447bf380600"></a>
## `pb_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `dest_struct` | `@` | C message structure to populate according to fields; callback fields must already be initialized. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct )
```

Decode a single protocol buffers message from input stream into a C structure. Returns true on success, false on any failure. The actual struct pointed to by dest must match the description in fields. Callback fields of the destination structure must be initialized by caller. All other fields will be initialized by this function.

Example usage:
MyMessage msg = {};
uint8_t buffer[64];
pb_istream_t stream;

// ... read some data into buffer ...

stream = pb_istream_from_buffer(buffer, count);
pb_decode(&stream, MyMessage_fields, &msg);

**Native result:** `bool`.

**Call shape [`pb_decode`](../document.lm2#L7816):**

```lm2
document\binary\nanopb\pb_decode(input_stream input_fields input_dest_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1280)

Source: [pb_decode.h:81](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L81) · [pb_decode.h:97](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)


<a id="method-capi_d09f8c7bad46bb3c"></a>
## `pb_decode_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@native_bool` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_bool ( pb_istream_t * stream , bool * dest )
```

Decode a bool value in varint format.

Field decoders

**Native result:** `bool`.

**Call shape [`pb_decode_bool`](../document.lm2#L7872):**

```lm2
document\binary\nanopb\pb_decode_bool(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1450)

Source: [pb_decode.c:1448](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L1448) · [pb_decode.h:182](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L182) · [pb_decode.h:183](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_bool](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)


<a id="method-capi_ec49aebf299e2229"></a>
## `pb_decode_double_as_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@float` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )
```

Decode a double value into float variable.

**Native result:** `bool`.

**Call shape [`pb_decode_double_as_float`](../document.lm2#L7846):**

```lm2
document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1767)

Source: [pb_decode.h:204](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L204) · [pb_decode.h:205](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_double_as_float](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)


<a id="method-capi_fa118257211c9d67"></a>
## `pb_decode_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `dest_struct` | `@` | C message structure to populate according to fields; callback fields must already be initialized. † |
| `flags` | `uint` | PB_DECODE_* options controlling initialization, length-delimited framing, and null-terminated messages. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_ex ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct , unsigned int flags )
```

Extended version of pb_decode, with several options to control the decoding process:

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

**Native result:** `bool`.

**Call shape [`pb_decode_ex`](../document.lm2#L7833):**

```lm2
document\binary\nanopb\pb_decode_ex(input_stream input_fields input_dest_struct input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1252)

Source: [pb_decode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L99) · [pb_decode.h:125](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_ex](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)


<a id="method-capi_442a0972c3731f98"></a>
## `pb_decode_fixed32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )
```

Decode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

**Native result:** `bool`.

**Call shape [`pb_decode_fixed32`](../document.lm2#L7792):**

```lm2
document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1474)

Source: [pb_decode.h:193](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L193) · [pb_decode.h:195](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_fixed32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)


<a id="method-capi_840a79ecd2f52735"></a>
## `pb_decode_fixed64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )
```

Decode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

**Native result:** `bool`.

**Call shape [`pb_decode_fixed64`](../document.lm2#L7799):**

```lm2
document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1497)

Source: [pb_decode.h:198](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L198) · [pb_decode.h:200](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_fixed64](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)


<a id="method-capi_d9aadb871499d889"></a>
## `pb_decode_svarint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@int64_t` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )
```

Decode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

**Native result:** `bool`.

**Call shape [`pb_decode_svarint`](../document.lm2#L7859):**

```lm2
document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1460)

Source: [pb_decode.h:185](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L185) · [pb_decode.h:188](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_svarint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)


<a id="method-capi_bc02e1b443fd3ecf"></a>
## `pb_decode_tag`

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

Decode the tag for the next field in the stream. Gives the wire type and field tag. At end of the message, returns false and sets eof to true.

**Native result:** `bool`.

**Call shape [`pb_decode_tag`](../document.lm2#L7920):**

```lm2
document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-294)

Source: [pb_decode.h:163](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L163) · [pb_decode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_tag](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)


<a id="method-capi_d4b0434a59cbbe38"></a>
## `pb_decode_varint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@uint64_t` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )
```

Decode an integer in the varint format. This works for enum, int32, int64, uint32 and uint64 field types.

**Native result:** `bool`.

**Call shape [`pb_decode_varint`](../document.lm2#L7946):**

```lm2
document\binary\nanopb\pb_decode_varint(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-246)

Source: [pb_decode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L170) · [pb_decode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_varint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)


<a id="method-capi_332269acbc6c4581"></a>
## `pb_decode_varint32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `dest` | `@uint32_t` | Destination storage for the operation result. † |

**LMX result type:** `native_bool`.

```c
bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )
```

Decode an integer in the varint format. This works for enum, int32, and uint32 field types.

**Native result:** `bool`.

**Call shape [`pb_decode_varint32`](../document.lm2#L7933):**

```lm2
document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-240)

Source: [pb_decode.h:178](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L178) · [pb_decode.h:180](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_varint32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)


<a id="method-capi_3eab66be499737ff"></a>
## `pb_default_field_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `istream` | `@pb_istream_t` | Input stream when decoding a callback field; null for encoding. † |
| `ostream` | `@pb_ostream_t` | Output stream when encoding a callback field; null for decoding. † |
| `field` | `@const_pb_field_t` | Current field descriptor used to locate and invoke its stored callback. † |

**LMX result type:** `native_bool`.

```c
extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )
```

**Native result:** `bool`.

**Call shape [`pb_default_field_callback`](../document.lm2#L7902):**

```lm2
document\binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-300)

Source: [pb.h:438](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb.h#L438)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb](https://github.com/nanopb/nanopb)


<a id="method-capi_33f10b4ea11fed0d"></a>
## `pb_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const_void_ptr` | Initialized C message structure matching fields, whose field values are encoded or measured. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

Encode a single protocol buffers message from C structure into a stream. Returns true on success, false on any failure. The actual struct pointed to by src_struct must match the description in fields. All required fields in the struct are assumed to have been filled in.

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

**Native result:** `bool`.

**Call shape [`pb_encode`](../document.lm2#L8069):**

```lm2
document\binary\nanopb\pb_encode(input_stream input_fields input_src_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-521)

Source: [pb_encode.c:517](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.c#L517) · [pb_encode.h:63](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L63) · [pb_encode.h:77](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)


<a id="method-capi_fd5681b3d8d2645f"></a>
## `pb_encode_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const_void_ptr` | Initialized C message structure matching fields, whose field values are encoded or measured. † |
| `flags` | `uint` | PB_ENCODE_* options for a length prefix or a trailing zero byte. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_ex ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct , unsigned int flags )
```

Extended version of pb_encode, with several options to control the encoding process:

PB_ENCODE_DELIMITED:      Prepend the length of message as a varint.
Corresponds to writeDelimitedTo() in Google's
protobuf API.

PB_ENCODE_NULLTERMINATED: Append a null byte to the message for termination.
NOTE: This behaviour is not supported in most other
protobuf implementations, so PB_ENCODE_DELIMITED
is a better option for compatibility.

**Native result:** `bool`.

**Call shape [`pb_encode_ex`](../document.lm2#L8096):**

```lm2
document\binary\nanopb\pb_encode_ex(input_stream input_fields input_src_struct input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-545)

Source: [pb_encode.h:79](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L79) · [pb_encode.h:93](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_ex](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)


<a id="method-capi_21725e27a32d82e2"></a>
## `pb_encode_fixed32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `const_void_ptr` | Address of the four-byte C value encoded as fixed32, sfixed32, or float. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )
```

Encode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

**Native result:** `bool`.

**Call shape [`pb_encode_fixed32`](../document.lm2#L7959):**

```lm2
document\binary\nanopb\pb_encode_fixed32(input_stream input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-646)

Source: [pb_encode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L168) · [pb_encode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_fixed32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)


<a id="method-capi_88816a066ece8c87"></a>
## `pb_encode_fixed64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `const_void_ptr` | Address of the eight-byte C value encoded as fixed64, sfixed64, or double. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )
```

Encode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

**Native result:** `bool`.

**Call shape [`pb_encode_fixed64`](../document.lm2#L7966):**

```lm2
document\binary\nanopb\pb_encode_fixed64(input_stream input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-663)

Source: [pb_encode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L173) · [pb_encode.h:175](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_fixed64](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)


<a id="method-capi_4d8e57d91903814f"></a>
## `pb_encode_float_as_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `float` | Scalar value to encode using the selected Protobuf numeric representation. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )
```

Encode a float value so that it appears like a double in the encoded message.

**Native result:** `bool`.

**Call shape [`pb_encode_float_as_double`](../document.lm2#L7979):**

```lm2
document\binary\nanopb\pb_encode_float_as_double(input_stream input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-964)

Source: [pb_encode.h:179](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L179) · [pb_encode.h:181](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_float_as_double](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)


<a id="method-capi_485f0b4ddeac7324"></a>
## `pb_encode_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `buffer` | `@const_pb_byte_t` | String or bytes-field payload to encode after its length. † |
| `size` | `size_t` | Payload length in bytes; a C-string terminator is not encoded. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )
```

Encode a string or bytes type field. For strings, pass strlen(s) as size.

**Native result:** `bool`.

**Call shape [`pb_encode_string`](../document.lm2#L8038):**

```lm2
document\binary\nanopb\pb_encode_string(input_stream input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-725)

Source: [pb_encode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L165) · [pb_encode.h:166](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_string](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)


<a id="method-capi_59ee3ef668f7aa1b"></a>
## `pb_encode_submessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const_void_ptr` | Initialized C message structure matching fields, whose field values are encoded or measured. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

Encode a submessage field. You need to pass the pb_field_t array and pointer to struct, just like with pb_encode(). This internally encodes the submessage twice, first to calculate message size and then to actually write it out.

**Native result:** `bool`.

**Call shape [`pb_encode_submessage`](../document.lm2#L8079):**

```lm2
document\binary\nanopb\pb_encode_submessage(input_stream input_fields input_src_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-733)

Source: [pb_encode.h:184](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L184) · [pb_encode.h:189](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_submessage](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)


<a id="method-capi_80b46ca6f04d3e98"></a>
## `pb_encode_svarint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `int64_t` | Scalar value to encode using the selected Protobuf numeric representation. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )
```

Encode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

**Native result:** `bool`.

**Call shape [`pb_encode_svarint`](../document.lm2#L7992):**

```lm2
document\binary\nanopb\pb_encode_svarint(input_stream input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-634)

Source: [pb_encode.h:157](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L157) · [pb_encode.h:160](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_svarint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)


<a id="method-capi_a54e4a7cd9436da1"></a>
## `pb_encode_tag`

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

Encode field header by manually specifying wire type. You need to use this if you want to write out packed arrays from a callback field.

**Native result:** `bool`.

**Call shape [`pb_encode_tag`](../document.lm2#L8008):**

```lm2
document\binary\nanopb\pb_encode_tag(input_stream input_wiretype input_field_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-684)

Source: [pb_encode.h:145](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L145) · [pb_encode.h:147](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_tag](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)


<a id="method-capi_cc645e2bce8325eb"></a>
## `pb_encode_tag_for_field`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `field` | `@const_pb_field_iter_t` | Field iterator whose current field supplies the number and type for the tag. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )
```

Encode field header based on type and field number defined in the field structure. Call this from the callback before writing out field contents.

**Native result:** `bool`.

**Call shape [`pb_encode_tag_for_field`](../document.lm2#L8052):**

```lm2
document\binary\nanopb\pb_encode_tag_for_field(input_stream input_field)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-690)

Source: [pb_encode.h:141](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L141) · [pb_encode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_tag_for_field](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)


<a id="method-capi_c147d1fb808842eb"></a>
## `pb_encode_varint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `value` | `uint64_t` | Scalar value to encode using the selected Protobuf numeric representation. † |

**LMX result type:** `native_bool`.

```c
bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )
```

Encode an integer in the varint format. This works for bool, enum, int32, int64, uint32 and uint64 field types.

**Native result:** `bool`.

**Call shape [`pb_encode_varint`](../document.lm2#L8109):**

```lm2
document\binary\nanopb\pb_encode_varint(input_stream input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-616)

Source: [pb_encode.h:149](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L149) · [pb_encode.h:152](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_encode_varint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)


<a id="method-capi_eb471c4867fb7323"></a>
## `pb_field_iter_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `desc` | `@const_pb_msgdesc_t` | Generated descriptor of the message whose fields will be traversed. † |
| `message` | `@` | C message instance whose field storage is associated with the iterator. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )
```

Initialize the field iterator structure to beginning. Returns false if the message type is empty.

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin`](../document.lm2#L7740):**

```lm2
document\binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-156)

Source: [pb_common.h:14](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L14) · [pb_common.h:16](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_begin](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)


<a id="method-capi_b893e321c12cd883"></a>
## `pb_field_iter_begin_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `desc` | `@const_pb_msgdesc_t` | Generated descriptor of the message whose fields will be traversed. † |
| `message` | `const_void_ptr` | C message instance whose field storage is associated with the iterator. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )
```

Same as pb_field_iter_begin(), but for const message pointer. Note that the pointers in pb_field_iter_t will be non-const but shouldn't be written to when using these functions.

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin_const`](../document.lm2#L7725):**

```lm2
document\binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-290)

Source: [pb_common.h:21](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L21) · [pb_common.h:24](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_begin_const](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)


<a id="method-capi_578b259e10b59f75"></a>
## `pb_field_iter_begin_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `extension` | `@pb_extension_t` | Extension record containing its descriptor, destination data, and linked extension state. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )
```

Get a field iterator for extension field.

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin_extension`](../document.lm2#L7753):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-166)

Source: [pb_common.h:18](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L18) · [pb_common.h:19](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_begin_extension](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)


<a id="method-capi_3eb6e85baedeaa3d"></a>
## `pb_field_iter_begin_extension_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `extension` | `@const_pb_extension_t` | Extension record containing its descriptor, destination data, and linked extension state. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )
```

**Native result:** `bool`.

**Call shape [`pb_field_iter_begin_extension_const`](../document.lm2#L7709):**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-295)

Source: [pb_common.h:25](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_begin_extension_const](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)


<a id="method-capi_9b9ee467dc069452"></a>
## `pb_field_iter_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |
| `tag` | `uint32_t` | Protobuf field number to locate in the message descriptor. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )
```

Advance the iterator until it points at a field with the given tag. Returns false if no such field exists.

**Native result:** `bool`.

**Call shape [`pb_field_iter_find`](../document.lm2#L7766):**

```lm2
document\binary\nanopb\pb_field_iter_find(input_iter input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-195)

Source: [pb_common.h:31](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L31) · [pb_common.h:33](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_find](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)


<a id="method-capi_0ce51e3e884ffe94"></a>
## `pb_field_iter_find_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_find_extension ( pb_field_iter_t * iter )
```

Find a field with type PB_LTYPE_EXTENSION, or return false if not found. There can be only one extension range field per message.

**Native result:** `bool`.

**Call shape [`pb_field_iter_find_extension`](../document.lm2#L8196):**

```lm2
document\binary\nanopb\pb_field_iter_find_extension(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-246)

Source: [pb_common.h:35](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L35) · [pb_common.h:37](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_find_extension](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)


<a id="method-capi_b1fbdf1349b110c0"></a>
## `pb_field_iter_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@pb_field_iter_t` | Field iterator tracking the current descriptor, tag, data pointer, array count, and field type. † |

**LMX result type:** `native_bool`.

```c
bool pb_field_iter_next ( pb_field_iter_t * iter )
```

Advance the iterator to the next field. Returns false when the iterator wraps back to the first field.

**Native result:** `bool`.

**Call shape [`pb_field_iter_next`](../document.lm2#L8202):**

```lm2
document\binary\nanopb\pb_field_iter_next(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-188)

Source: [pb_common.h:27](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L27) · [pb_common.h:29](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_field_iter_next](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)


<a id="method-capi_2c2de848b28f8979"></a>
## `pb_get_encoded_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `@size_t` | Receives the byte length that encoding the supplied message would produce. † |
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `src_struct` | `const_void_ptr` | Initialized C message structure matching fields, whose field values are encoded or measured. † |

**LMX result type:** `native_bool`.

```c
bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )
```

Encode the message to get the size of the encoded data, but do not store the data.

**Native result:** `bool`.

**Call shape [`pb_get_encoded_size`](../document.lm2#L8124):**

```lm2
document\binary\nanopb\pb_get_encoded_size(input_size input_fields input_src_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-566)

Source: [pb_encode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L99) · [pb_encode.h:101](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_get_encoded_size](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)


<a id="method-capi_749724f6a09cbfc0"></a>
## `pb_istream_from_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@const_pb_byte_t` | Encoded message bytes backing the input stream. † |
| `msglen` | `size_t` | Actual encoded message length in bytes, not the allocation capacity. † |

**LMX result type:** `pb_istream_t`.

```c
pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )
```

Create an input stream for reading from a memory buffer.

msglen should be the actual length of the message, not the full size of
allocated buffer.

Alternatively, you can use a custom stream that reads directly from e.g.
a file or a network socket.

**Native result:** `pb_istream_t`.

**Call shape [`pb_istream_from_buffer`](../document.lm2#L7669):**

```lm2
document\binary\nanopb\pb_istream_from_buffer(input_buf input_msglen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-143)

Source: [pb_decode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L143) · [pb_decode.h:151](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_istream_from_buffer](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)


<a id="method-capi_310818ad93097060"></a>
## `pb_make_string_substream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `substream` | `@pb_istream_t` | Receives a length-limited input view of the next length-delimited payload. † |

**LMX result type:** `native_bool`.

```c
bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

Make a limited-length substream for reading a PB_WT_STRING field.

Decode string length from stream and return a substream with limited length.
Remember to close the substream using pb_close_string_substream().

**Native result:** `bool`.

**Call shape [`pb_make_string_substream`](../document.lm2#L8221):**

```lm2
document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-365)

Source: [pb_decode.c:362](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L362) · [pb_decode.h:208](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L208) · [pb_decode.h:209](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_make_string_substream](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)


<a id="method-capi_8176051447849d37"></a>
## `pb_ostream_from_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@pb_byte_t` | Writable byte buffer receiving encoded message data. † |
| `bufsize` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `pb_ostream_t`.

```c
pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )
```

Create an output stream for writing into a memory buffer. The number of bytes written can be found in stream.bytes_written after encoding the message.

Alternatively, you can use a custom stream that writes directly to e.g.
a file or a network socket.

**Native result:** `pb_ostream_t`.

**Call shape [`pb_ostream_from_buffer`](../document.lm2#L7697):**

```lm2
document\binary\nanopb\pb_ostream_from_buffer(input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-72)

Source: [pb_encode.h:107](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L107) · [pb_encode.h:114](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_ostream_from_buffer](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)


<a id="method-capi_82670cb00e26698b"></a>
## `pb_read`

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

Function to read from a pb_istream_t. You can use this if you need to read some custom header data, or to read data in field callbacks.

**Native result:** `bool`.

**Call shape [`pb_read`](../document.lm2#L7888):**

```lm2
document\binary\nanopb\pb_read(input_stream input_buf input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-82)

Source: [pb_decode.h:153](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L153) · [pb_decode.h:156](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_read](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)


<a id="method-capi_e214601120be9049"></a>
## `pb_release`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fields` | `@const_pb_msgdesc_t` | Generated message descriptor defining field numbers, storage layout, types, and callbacks for the C message structure. † |
| `dest_struct` | `@` | Decoded C message structure whose dynamically allocated pointer fields are released. † |

```c
void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )
```

Release any allocated pointer fields. If you use dynamic allocation, you should call this for any successfully decoded message when you are done with it. If pb_decode() returns with an error, the message is already released.

**Native result:** `void`.

**Call shape [`pb_release`](../document.lm2#L7683):**

```lm2
document\binary\nanopb\pb_release(input_fields input_dest_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [pb_decode.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1424) · [pb_decode.c:1440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1440)

Source: [pb_decode.h:133](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L133) · [pb_decode.h:137](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_release](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)


<a id="method-capi_ce05218773a74065"></a>
## `pb_skip_field`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_istream_t` | Protobuf input stream: read callback and state, remaining byte limit, and error information. † |
| `wire_type` | `pb_wire_type_t` | Wire type of the field payload to skip, already obtained from its tag. † |

**LMX result type:** `native_bool`.

```c
bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )
```

Skip the field payload data, given the wire type.

**Native result:** `bool`.

**Call shape [`pb_skip_field`](../document.lm2#L7779):**

```lm2
document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_decode.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-311)

Source: [pb_decode.h:167](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L167) · [pb_decode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_skip_field](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)


<a id="method-capi_a91b7bd7b30e865e"></a>
## `pb_validate_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated UTF-8 byte string whose encoding is checked. † |

**LMX result type:** `native_bool`.

```c
bool pb_validate_utf8 ( const char * s )
```

Validate UTF-8 text string

**Native result:** `bool`.

**Call shape [`pb_validate_utf8`](../document.lm2#L7606):**

```lm2
document\binary\nanopb\pb_validate_utf8(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_common.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-334)

Source: [pb_common.h:40](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L40) · [pb_common.h:41](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_validate_utf8](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)


<a id="method-capi_7cbc287123f968c0"></a>
## `pb_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@pb_ostream_t` | Protobuf output stream: write callback and state, byte limit, and number of bytes written. † |
| `buf` | `@const_pb_byte_t` | Source bytes to append to the output stream. † |
| `count` | `size_t` | Number of bytes to transfer through the stream. † |

**LMX result type:** `native_bool`.

```c
bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )
```

Function to write into a pb_ostream_t stream. You can use this if you need to append or prepend some custom headers to the message.

**Native result:** `bool`.

**Call shape [`pb_write`](../document.lm2#L8024):**

```lm2
document\binary\nanopb\pb_write(input_stream input_buf input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pb_encode.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_encode.c&lang=en#line-93)

Source: [pb_encode.h:131](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L131) · [pb_encode.h:134](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_write](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)
