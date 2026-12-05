# Encoding and writing — 2

Encoding and writing — the CMP, MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-write"></a>
## Encoding and writing

An encoder writes values and container boundaries in sequence. Close each array or map, then finish encoding and obtain the actual output byte range.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `size`, `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3369)
- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3382)
- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3395)
- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4945) — Finishes writing an array.
- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4981) — Finishes writing a map.
- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6762)
- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6802)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `writer`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `b`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3343)
- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3356)
- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3472)
- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3485)
- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3498)
- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3511)
- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3684)
- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3697)
- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3710)
- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3723)
- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3736)
- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3762)
- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6124)
- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6138)
- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6828)
- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6841)
- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6906)
- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6919)
- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6932)
- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6945)
- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8014)
- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8067)
- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8107)
- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8172) — Writes an integer in the most efficient packing available.
- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8225) — Writes a double from a raw uint64_t.
- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8238) — Writes a float from a raw uint32_t.
- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8330) — Writes an 16-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8343) — Writes an 32-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8356) — Writes an 64-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8369) — Writes an 8-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8382) — Writes an unsigned integer in the most efficient packing available.
- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L577)
- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L618)
- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L658)

<a id="example-capi_c147d1fb808842eb"></a>
#### Example: `document\binary\pb_encode_varint`

Encode the unsigned integer 150 as a two-byte Protocol Buffers varint.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_nanopb\capi_c147d1fb808842eb(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `stream` | A writable pb_ostream_t created with pb_ostream_from_buffer over a live two-byte output buffer, reset before each test. |
| `value` | `150` — Unsigned integer to encode. |

Conditions of this example:

- Keep stream and buffer alive through the call and verify bytes_written = 2 and output bytes [150, 1] after successful encoding.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L81)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `buffer` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3196)
- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3209)
- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3222)
- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3236)
- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3249)
- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3263)
- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3276)
- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3290)
- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3316)
- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3330)
- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3421)
- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3537)
- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3551)
- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3565)
- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3578)
- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3592)
- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3605)
- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3619)
- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3632)
- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3645)
- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3658)
- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4957) — Finishes writing a binary blob.
- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4969) — Finishes writing an extended type binary data blob.
- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4993) — Finishes writing a string.
- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6775) — Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.
- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6788) — Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.
- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6815) — Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.
- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8000) — Writes a binary blob.
- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8027) — Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.
- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8041) — Writes a null-terminated string. (The null-terminator is not written.)
- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8054) — Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)
- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8080) — Writes an extension type.
- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8199)
- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8211) — Write a pre-encoded messagepack object
- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8251)
- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8265) — Writes a MessagePack object header (an MPack Tag.)
- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8305)
- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8409) — Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)
- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8422) — Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)
- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8471)
- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8483) — Cleans up the MPack writer, flushing and closing the underlying stream, if any.
- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8613) — Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.
- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8678)
- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L590)
- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L631)
- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L645)
- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L802)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3303)
- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3408)
- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3433)
- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3446)
- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3459)
- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3524)
- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3672)
- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/archives_cmp.lm3#L3749)
- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3646) — Starts building an array.
- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3658) — Starts building a map.
- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3670)
- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3682)
- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3694) — Completes an array being built.
- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3706) — Completes a map being built.
- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5005) — Finishes writing the given compound type.
- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6854)
- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6867)
- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6880)
- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6893)
- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7987)
- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8095) — Writes a boolean with value false.
- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8120) — Writes a 16-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8133) — Writes a 32-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8146) — Writes a 64-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8159) — Writes an 8-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8185)
- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8278)
- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8292) — Writes a timestamp with the given number of seconds (and zero nanoseconds).
- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8318) — Writes a boolean with value true.
- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8395) — Writes a string, ensuring that it is valid UTF-8.
- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8435)
- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8447)
- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8459)
- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8495) — Queries the error state of the MPack writer.
- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8507) — Places the writer in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8520) — Flushes any buffered data to the underlying stream.
- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8532) — Initializes an MPack writer with the given buffer.
- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8546) — Initializes an MPack writer directly into an error state.
- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8559)
- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8572) — Initializes an MPack writer that writes to a file.
- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8585) — Initializes an MPack writer using a growable buffer.
- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8599) — Initializes an MPack writer that writes to a libc FILE.
- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8626) — Sets the error function to call when an error is flagged on the writer.
- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8639) — Sets the flush function to write out the data when the buffer is full.
- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8652) — Sets the teardown function to call when the writer is destroyed.
- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8665) — Sets the version of the MessagePack spec that will be generated.
- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8691)
- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8704)
- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8717)
- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/archives_mpack.lm3#L8731)
- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L522)
- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L536)
- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L551)
- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L564)
- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L604)
- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L762)
- [`document\binary\pb_write`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L867)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
