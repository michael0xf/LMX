# archives:nanopb — method reference

Pinned source version: `nanopb-0.4.9.3`. License: Zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_1695c2b640333caa"></a>
## `pb_close_string_substream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `substream` | `pb_istream_t *` | Parameter of the source C declaration. |

```c
bool pb_close_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_close_string_substream(stream := input_stream; substream := input_substream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:210](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eacca447bf380600"></a>
## `pb_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `dest_struct` | `void *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
document\binary\nanopb\pb_decode(stream := input_stream; fields := input_fields; dest_struct := input_dest_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:81](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L81) · [pb_decode.h:97](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)


<a id="method-capi_d09f8c7bad46bb3c"></a>
## `pb_decode_bool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `bool *` | Parameter of the source C declaration. |

```c
bool pb_decode_bool ( pb_istream_t * stream , bool * dest )
```

Decode a bool value in varint format.

Field decoders

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_bool(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.c:1448](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L1448) · [pb_decode.h:182](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L182) · [pb_decode.h:183](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)


<a id="method-capi_ec49aebf299e2229"></a>
## `pb_decode_double_as_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `float *` | Parameter of the source C declaration. |

```c
bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )
```

Decode a double value into float variable.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_double_as_float(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:204](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L204) · [pb_decode.h:205](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)


<a id="method-capi_fa118257211c9d67"></a>
## `pb_decode_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `dest_struct` | `void *` | Parameter of the source C declaration. |
| `flags` | `unsigned int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_ex(stream := input_stream; fields := input_fields; dest_struct := input_dest_struct; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L99) · [pb_decode.h:125](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)


<a id="method-capi_442a0972c3731f98"></a>
## `pb_decode_fixed32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `void *` | Parameter of the source C declaration. |

```c
bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )
```

Decode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_fixed32(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:193](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L193) · [pb_decode.h:195](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)


<a id="method-capi_840a79ecd2f52735"></a>
## `pb_decode_fixed64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `void *` | Parameter of the source C declaration. |

```c
bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )
```

Decode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_fixed64(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:198](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L198) · [pb_decode.h:200](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)


<a id="method-capi_d9aadb871499d889"></a>
## `pb_decode_svarint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `int64_t *` | Parameter of the source C declaration. |

```c
bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )
```

Decode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_svarint(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:185](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L185) · [pb_decode.h:188](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)


<a id="method-capi_bc02e1b443fd3ecf"></a>
## `pb_decode_tag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `wire_type` | `pb_wire_type_t *` | Parameter of the source C declaration. |
| `tag` | `uint32_t *` | Parameter of the source C declaration. |
| `eof` | `bool *` | Parameter of the source C declaration. |

```c
bool pb_decode_tag ( pb_istream_t * stream , pb_wire_type_t * wire_type , uint32_t * tag , bool * eof )
```

Decode the tag for the next field in the stream. Gives the wire type and field tag. At end of the message, returns false and sets eof to true.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_tag(stream := input_stream; wire_type := input_wire_type; tag := input_tag; eof := input_eof)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:163](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L163) · [pb_decode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)


<a id="method-capi_d4b0434a59cbbe38"></a>
## `pb_decode_varint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `uint64_t *` | Parameter of the source C declaration. |

```c
bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )
```

Decode an integer in the varint format. This works for enum, int32, int64, uint32 and uint64 field types.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_varint(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L170) · [pb_decode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)


<a id="method-capi_332269acbc6c4581"></a>
## `pb_decode_varint32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `dest` | `uint32_t *` | Parameter of the source C declaration. |

```c
bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )
```

Decode an integer in the varint format. This works for enum, int32, and uint32 field types.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_decode_varint32(stream := input_stream; dest := input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:178](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L178) · [pb_decode.h:180](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)


<a id="method-capi_3eab66be499737ff"></a>
## `pb_default_field_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `istream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `ostream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `field` | `const pb_field_t *` | Parameter of the source C declaration. |

```c
extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_default_field_callback(istream := input_istream; ostream := input_ostream; field := input_field)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb.h:438](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb.h#L438)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33f10b4ea11fed0d"></a>
## `pb_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `src_struct` | `const void *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
document\binary\nanopb\pb_encode(stream := input_stream; fields := input_fields; src_struct := input_src_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.c:517](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.c#L517) · [pb_encode.h:63](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L63) · [pb_encode.h:77](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L77)


<a id="method-capi_fd5681b3d8d2645f"></a>
## `pb_encode_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `src_struct` | `const void *` | Parameter of the source C declaration. |
| `flags` | `unsigned int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_ex(stream := input_stream; fields := input_fields; src_struct := input_src_struct; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:79](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L79) · [pb_encode.h:93](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L93)


<a id="method-capi_21725e27a32d82e2"></a>
## `pb_encode_fixed32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `value` | `const void *` | Parameter of the source C declaration. |

```c
bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )
```

Encode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_fixed32(stream := input_stream; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L168) · [pb_encode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L170)


<a id="method-capi_88816a066ece8c87"></a>
## `pb_encode_fixed64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `value` | `const void *` | Parameter of the source C declaration. |

```c
bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )
```

Encode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_fixed64(stream := input_stream; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L173) · [pb_encode.h:175](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L175)


<a id="method-capi_4d8e57d91903814f"></a>
## `pb_encode_float_as_double`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `value` | `float` | Parameter of the source C declaration. |

```c
bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )
```

Encode a float value so that it appears like a double in the encoded message.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_float_as_double(stream := input_stream; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:179](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L179) · [pb_encode.h:181](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L181)


<a id="method-capi_485f0b4ddeac7324"></a>
## `pb_encode_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `buffer` | `const pb_byte_t *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )
```

Encode a string or bytes type field. For strings, pass strlen(s) as size.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_string(stream := input_stream; buffer := input_buffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L165) · [pb_encode.h:166](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L166)


<a id="method-capi_59ee3ef668f7aa1b"></a>
## `pb_encode_submessage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `src_struct` | `const void *` | Parameter of the source C declaration. |

```c
bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )
```

Encode a submessage field. You need to pass the pb_field_t array and pointer to struct, just like with pb_encode(). This internally encodes the submessage twice, first to calculate message size and then to actually write it out.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_submessage(stream := input_stream; fields := input_fields; src_struct := input_src_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:184](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L184) · [pb_encode.h:189](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L189)


<a id="method-capi_80b46ca6f04d3e98"></a>
## `pb_encode_svarint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `value` | `int64_t` | Parameter of the source C declaration. |

```c
bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )
```

Encode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_svarint(stream := input_stream; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:157](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L157) · [pb_encode.h:160](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L160)


<a id="method-capi_a54e4a7cd9436da1"></a>
## `pb_encode_tag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `wiretype` | `pb_wire_type_t` | Parameter of the source C declaration. |
| `field_number` | `uint32_t` | Parameter of the source C declaration. |

```c
bool pb_encode_tag ( pb_ostream_t * stream , pb_wire_type_t wiretype , uint32_t field_number )
```

Encode field header by manually specifying wire type. You need to use this if you want to write out packed arrays from a callback field.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_tag(stream := input_stream; wiretype := input_wiretype; field_number := input_field_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:145](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L145) · [pb_encode.h:147](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L147)


<a id="method-capi_cc645e2bce8325eb"></a>
## `pb_encode_tag_for_field`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `field` | `const pb_field_iter_t *` | Parameter of the source C declaration. |

```c
bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )
```

Encode field header based on type and field number defined in the field structure. Call this from the callback before writing out field contents.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_tag_for_field(stream := input_stream; field := input_field)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:141](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L141) · [pb_encode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L143)


<a id="method-capi_c147d1fb808842eb"></a>
## `pb_encode_varint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `value` | `uint64_t` | Parameter of the source C declaration. |

```c
bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )
```

Encode an integer in the varint format. This works for bool, enum, int32, int64, uint32 and uint64 field types.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_encode_varint(stream := input_stream; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:149](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L149) · [pb_encode.h:152](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L152)


<a id="method-capi_eb471c4867fb7323"></a>
## `pb_field_iter_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |
| `desc` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `message` | `void *` | Parameter of the source C declaration. |

```c
bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )
```

Initialize the field iterator structure to beginning. Returns false if the message type is empty.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_begin(iter := input_iter; desc := input_desc; message := input_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:14](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L14) · [pb_common.h:16](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L16)


<a id="method-capi_b893e321c12cd883"></a>
## `pb_field_iter_begin_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |
| `desc` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `message` | `const void *` | Parameter of the source C declaration. |

```c
bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )
```

Same as pb_field_iter_begin(), but for const message pointer. Note that the pointers in pb_field_iter_t will be non-const but shouldn't be written to when using these functions.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_begin_const(iter := input_iter; desc := input_desc; message := input_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:21](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L21) · [pb_common.h:24](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L24)


<a id="method-capi_578b259e10b59f75"></a>
## `pb_field_iter_begin_extension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |
| `extension` | `pb_extension_t *` | Parameter of the source C declaration. |

```c
bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )
```

Get a field iterator for extension field.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension(iter := input_iter; extension := input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:18](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L18) · [pb_common.h:19](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L19)


<a id="method-capi_3eb6e85baedeaa3d"></a>
## `pb_field_iter_begin_extension_const`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |
| `extension` | `const pb_extension_t *` | Parameter of the source C declaration. |

```c
bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )
```

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_begin_extension_const(iter := input_iter; extension := input_extension)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:25](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b9ee467dc069452"></a>
## `pb_field_iter_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |
| `tag` | `uint32_t` | Parameter of the source C declaration. |

```c
bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )
```

Advance the iterator until it points at a field with the given tag. Returns false if no such field exists.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_find(iter := input_iter; tag := input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:31](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L31) · [pb_common.h:33](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L33)


<a id="method-capi_0ce51e3e884ffe94"></a>
## `pb_field_iter_find_extension`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |

```c
bool pb_field_iter_find_extension ( pb_field_iter_t * iter )
```

Find a field with type PB_LTYPE_EXTENSION, or return false if not found. There can be only one extension range field per message.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_find_extension(iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:35](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L35) · [pb_common.h:37](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L37)


<a id="method-capi_b1fbdf1349b110c0"></a>
## `pb_field_iter_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `iter` | `pb_field_iter_t *` | Parameter of the source C declaration. |

```c
bool pb_field_iter_next ( pb_field_iter_t * iter )
```

Advance the iterator to the next field. Returns false when the iterator wraps back to the first field.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_field_iter_next(iter := input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:27](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L27) · [pb_common.h:29](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L29)


<a id="method-capi_2c2de848b28f8979"></a>
## `pb_get_encoded_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `size_t *` | Parameter of the source C declaration. |
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `src_struct` | `const void *` | Parameter of the source C declaration. |

```c
bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )
```

Encode the message to get the size of the encoded data, but do not store the data.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_get_encoded_size(size := input_size; fields := input_fields; src_struct := input_src_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L99) · [pb_encode.h:101](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L101)


<a id="method-capi_749724f6a09cbfc0"></a>
## `pb_istream_from_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `const pb_byte_t *` | Parameter of the source C declaration. |
| `msglen` | `size_t` | Parameter of the source C declaration. |

```c
pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )
```

Create an input stream for reading from a memory buffer.

msglen should be the actual length of the message, not the full size of
allocated buffer.

Alternatively, you can use a custom stream that reads directly from e.g.
a file or a network socket.

**Native result:** `pb_istream_t`.

**Call shape:**

```lm2
document\binary\nanopb\pb_istream_from_buffer(buf := input_buf; msglen := input_msglen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L143) · [pb_decode.h:151](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)


<a id="method-capi_310818ad93097060"></a>
## `pb_make_string_substream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `substream` | `pb_istream_t *` | Parameter of the source C declaration. |

```c
bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )
```

Make a limited-length substream for reading a PB_WT_STRING field.

Decode string length from stream and return a substream with limited length.
Remember to close the substream using pb_close_string_substream().

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_make_string_substream(stream := input_stream; substream := input_substream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.c:362](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L362) · [pb_decode.h:208](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L208) · [pb_decode.h:209](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)


<a id="method-capi_8176051447849d37"></a>
## `pb_ostream_from_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `pb_byte_t *` | Parameter of the source C declaration. |
| `bufsize` | `size_t` | Parameter of the source C declaration. |

```c
pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )
```

Create an output stream for writing into a memory buffer. The number of bytes written can be found in stream.bytes_written after encoding the message.

Alternatively, you can use a custom stream that writes directly to e.g.
a file or a network socket.

**Native result:** `pb_ostream_t`.

**Call shape:**

```lm2
document\binary\nanopb\pb_ostream_from_buffer(buf := input_buf; bufsize := input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:107](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L107) · [pb_encode.h:114](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L114)


<a id="method-capi_82670cb00e26698b"></a>
## `pb_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `buf` | `pb_byte_t *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |

```c
bool pb_read ( pb_istream_t * stream , pb_byte_t * buf , size_t count )
```

Function to read from a pb_istream_t. You can use this if you need to read some custom header data, or to read data in field callbacks.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_read(stream := input_stream; buf := input_buf; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:153](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L153) · [pb_decode.h:156](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)


<a id="method-capi_e214601120be9049"></a>
## `pb_release`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fields` | `const pb_msgdesc_t *` | Parameter of the source C declaration. |
| `dest_struct` | `void *` | Parameter of the source C declaration. |

```c
void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )
```

Release any allocated pointer fields. If you use dynamic allocation, you should call this for any successfully decoded message when you are done with it. If pb_decode() returns with an error, the message is already released.

**Native result:** `void`.

**Call shape:**

```lm2
document\binary\nanopb\pb_release(fields := input_fields; dest_struct := input_dest_struct)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:133](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L133) · [pb_decode.h:137](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)


<a id="method-capi_ce05218773a74065"></a>
## `pb_skip_field`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_istream_t *` | Parameter of the source C declaration. |
| `wire_type` | `pb_wire_type_t` | Parameter of the source C declaration. |

```c
bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )
```

Skip the field payload data, given the wire type.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_skip_field(stream := input_stream; wire_type := input_wire_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_decode.h:167](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L167) · [pb_decode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)


<a id="method-capi_a91b7bd7b30e865e"></a>
## `pb_validate_utf8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
bool pb_validate_utf8 ( const char * s )
```

Validate UTF-8 text string

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_validate_utf8(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_common.h:40](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L40) · [pb_common.h:41](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_common.h#L41)


<a id="method-capi_7cbc287123f968c0"></a>
## `pb_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `stream` | `pb_ostream_t *` | Parameter of the source C declaration. |
| `buf` | `const pb_byte_t *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |

```c
bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )
```

Function to write into a pb_ostream_t stream. You can use this if you need to append or prepend some custom headers to the message.

**Native result:** `bool`.

**Call shape:**

```lm2
document\binary\nanopb\pb_write(stream := input_stream; buf := input_buf; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pb_encode.h:131](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L131) · [pb_encode.h:134](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_encode.h#L134)
