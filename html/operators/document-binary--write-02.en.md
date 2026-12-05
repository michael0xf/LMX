# Encoding and writing — 2

Encoding and writing — the CMP, MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L542) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3549) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10994) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-write"></a>
## Encoding and writing

An encoder writes values and container boundaries in sequence. Close each array or map, then finish encoding and obtain the actual output byte range.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `size`, `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_map`](../../docs/core_catalog/bindings/document.lm2#L23135)
- [`document\binary\cmp_write_map16`](../../docs/core_catalog/bindings/document.lm2#L23136)
- [`document\binary\cmp_write_map32`](../../docs/core_catalog/bindings/document.lm2#L23137)
- [`document\binary\mpack_finish_array`](../../docs/core_catalog/bindings/document.lm2#L23281) — Finishes writing an array.
- [`document\binary\mpack_finish_map`](../../docs/core_catalog/bindings/document.lm2#L23284) — Finishes writing a map.
- [`document\binary\mpack_start_array`](../../docs/core_catalog/bindings/document.lm2#L23423)
- [`document\binary\mpack_start_map`](../../docs/core_catalog/bindings/document.lm2#L23426)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `writer`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `b`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `count` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |

- [`document\binary\cmp_write_float`](../../docs/core_catalog/bindings/document.lm2#L23133)
- [`document\binary\cmp_write_integer`](../../docs/core_catalog/bindings/document.lm2#L23134)
- [`document\binary\cmp_write_s16`](../../docs/core_catalog/bindings/document.lm2#L23143)
- [`document\binary\cmp_write_s32`](../../docs/core_catalog/bindings/document.lm2#L23144)
- [`document\binary\cmp_write_s64`](../../docs/core_catalog/bindings/document.lm2#L23145)
- [`document\binary\cmp_write_s8`](../../docs/core_catalog/bindings/document.lm2#L23146)
- [`document\binary\cmp_write_u16`](../../docs/core_catalog/bindings/document.lm2#L23159)
- [`document\binary\cmp_write_u32`](../../docs/core_catalog/bindings/document.lm2#L23160)
- [`document\binary\cmp_write_u64`](../../docs/core_catalog/bindings/document.lm2#L23161)
- [`document\binary\cmp_write_u8`](../../docs/core_catalog/bindings/document.lm2#L23162)
- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/bindings/document.lm2#L23163)
- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/bindings/document.lm2#L23165)
- [`document\binary\mpack_print_append`](../../docs/core_catalog/bindings/document.lm2#L23375)
- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/bindings/document.lm2#L23376)
- [`document\binary\mpack_store_double`](../../docs/core_catalog/bindings/document.lm2#L23428)
- [`document\binary\mpack_store_float`](../../docs/core_catalog/bindings/document.lm2#L23429)
- [`document\binary\mpack_store_u16`](../../docs/core_catalog/bindings/document.lm2#L23434)
- [`document\binary\mpack_store_u32`](../../docs/core_catalog/bindings/document.lm2#L23435)
- [`document\binary\mpack_store_u64`](../../docs/core_catalog/bindings/document.lm2#L23436)
- [`document\binary\mpack_store_u8`](../../docs/core_catalog/bindings/document.lm2#L23437)
- [`document\binary\mpack_write_bool`](../../docs/core_catalog/bindings/document.lm2#L23522)
- [`document\binary\mpack_write_double`](../../docs/core_catalog/bindings/document.lm2#L23526)
- [`document\binary\mpack_write_float`](../../docs/core_catalog/bindings/document.lm2#L23529)
- [`document\binary\mpack_write_int`](../../docs/core_catalog/bindings/document.lm2#L23534) — Writes an integer in the most efficient packing available.
- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/bindings/document.lm2#L23538) — Writes a double from a raw uint64_t.
- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/bindings/document.lm2#L23539) — Writes a float from a raw uint32_t.
- [`document\binary\mpack_write_u16`](../../docs/core_catalog/bindings/document.lm2#L23546) — Writes an 16-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u32`](../../docs/core_catalog/bindings/document.lm2#L23547) — Writes an 32-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u64`](../../docs/core_catalog/bindings/document.lm2#L23548) — Writes an 64-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u8`](../../docs/core_catalog/bindings/document.lm2#L23549) — Writes an 8-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_uint`](../../docs/core_catalog/bindings/document.lm2#L23550) — Writes an unsigned integer in the most efficient packing available.
- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/bindings/document.lm2#L23594)
- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/bindings/document.lm2#L23597)
- [`document\binary\pb_encode_varint`](../../docs/core_catalog/bindings/document.lm2#L23600)

<a id="example-capi_c147d1fb808842eb"></a>
#### Example: `document\binary\pb_encode_varint`

Encode the unsigned integer 150 as a two-byte Protocol Buffers varint.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\nanopb\prepared\pb_encode_varint(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `stream` | A writable pb_ostream_t created with pb_ostream_from_buffer over a live two-byte output buffer, reset before each test. |
| `value` | `150` — Unsigned integer to encode. |

Conditions of this example:

- Keep stream and buffer alive through the call and verify bytes_written = 2 and output bytes [150, 1] after successful encoding.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L56) · [LMX test](../../docs/core_catalog/bindings/archives_nanopb.help.lmx#L82)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type`, `exttype`, `tag`, `wiretype`, `field_number`, `field` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `buffer` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L23122)
- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L23123)
- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/bindings/document.lm2#L23124)
- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L23125)
- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/bindings/document.lm2#L23126)
- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L23127)
- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/bindings/document.lm2#L23128)
- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L23129)
- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/bindings/document.lm2#L23131)
- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/bindings/document.lm2#L23132)
- [`document\binary\cmp_write_nil`](../../docs/core_catalog/bindings/document.lm2#L23139)
- [`document\binary\cmp_write_str`](../../docs/core_catalog/bindings/document.lm2#L23148)
- [`document\binary\cmp_write_str16`](../../docs/core_catalog/bindings/document.lm2#L23149)
- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/bindings/document.lm2#L23150)
- [`document\binary\cmp_write_str32`](../../docs/core_catalog/bindings/document.lm2#L23151)
- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/bindings/document.lm2#L23152)
- [`document\binary\cmp_write_str8`](../../docs/core_catalog/bindings/document.lm2#L23153)
- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/bindings/document.lm2#L23154)
- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/bindings/document.lm2#L23155)
- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/bindings/document.lm2#L23156)
- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/bindings/document.lm2#L23157)
- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/bindings/document.lm2#L23282) — Finishes writing a binary blob.
- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/bindings/document.lm2#L23283) — Finishes writing an extended type binary data blob.
- [`document\binary\mpack_finish_str`](../../docs/core_catalog/bindings/document.lm2#L23285) — Finishes writing a string.
- [`document\binary\mpack_start_bin`](../../docs/core_catalog/bindings/document.lm2#L23424) — Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.
- [`document\binary\mpack_start_ext`](../../docs/core_catalog/bindings/document.lm2#L23425) — Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.
- [`document\binary\mpack_start_str`](../../docs/core_catalog/bindings/document.lm2#L23427) — Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.
- [`document\binary\mpack_write_bin`](../../docs/core_catalog/bindings/document.lm2#L23521) — Writes a binary blob.
- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/bindings/document.lm2#L23523) — Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.
- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/bindings/document.lm2#L23524) — Writes a null-terminated string. (The null-terminator is not written.)
- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23525) — Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)
- [`document\binary\mpack_write_ext`](../../docs/core_catalog/bindings/document.lm2#L23527) — Writes an extension type.
- [`document\binary\mpack_write_nil`](../../docs/core_catalog/bindings/document.lm2#L23536)
- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/bindings/document.lm2#L23537) — Write a pre-encoded messagepack object
- [`document\binary\mpack_write_str`](../../docs/core_catalog/bindings/document.lm2#L23540)
- [`document\binary\mpack_write_tag`](../../docs/core_catalog/bindings/document.lm2#L23541) — Writes a MessagePack object header (an MPack Tag.)
- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/bindings/document.lm2#L23544)
- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L23552) — Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)
- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/bindings/document.lm2#L23553) — Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)
- [`document\binary\mpack_writer_context`](../../docs/core_catalog/bindings/document.lm2#L23557)
- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L23558) — Cleans up the MPack writer, flushing and closing the underlying stream, if any.
- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/bindings/document.lm2#L23568) — Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.
- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L23573)
- [`document\binary\pb_encode_string`](../../docs/core_catalog/bindings/document.lm2#L23595)
- [`document\binary\pb_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L23598)
- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/bindings/document.lm2#L23599)
- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L23611)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `writer`, `ctx`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `val`, `data` | A value to encode: number, boolean, text or byte range. Supply text/byte-buffer length in the field used by that variant. |
| `size`, `count`, `length` | A container element count or string-data length; UsefulOutBuf positions and lengths are measured in bytes. |
| `type` | A format type or semantic tag. In Protocol Buffers, field_number selects a field and wiretype defines its representation. |
| `src_struct`, `fields`, `buffer`, `flush`, `teardown`, `error_fn`, `close_when_done` | A nested encoder is linked to its parent; Nanopb takes a field descriptor and source object. Finish returns the encoded range, while callbacks handle output and teardown. |

- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/bindings/document.lm2#L23130)
- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/bindings/document.lm2#L23138)
- [`document\binary\cmp_write_object`](../../docs/core_catalog/bindings/document.lm2#L23140)
- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/bindings/document.lm2#L23141)
- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/bindings/document.lm2#L23142)
- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/bindings/document.lm2#L23147)
- [`document\binary\cmp_write_true`](../../docs/core_catalog/bindings/document.lm2#L23158)
- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/bindings/document.lm2#L23164)
- [`document\binary\mpack_build_array`](../../docs/core_catalog/bindings/document.lm2#L23181) — Starts building an array.
- [`document\binary\mpack_build_map`](../../docs/core_catalog/bindings/document.lm2#L23182) — Starts building a map.
- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/bindings/document.lm2#L23183)
- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/bindings/document.lm2#L23184)
- [`document\binary\mpack_complete_array`](../../docs/core_catalog/bindings/document.lm2#L23185) — Completes an array being built.
- [`document\binary\mpack_complete_map`](../../docs/core_catalog/bindings/document.lm2#L23186) — Completes a map being built.
- [`document\binary\mpack_finish_type`](../../docs/core_catalog/bindings/document.lm2#L23286) — Finishes writing the given compound type.
- [`document\binary\mpack_store_i16`](../../docs/core_catalog/bindings/document.lm2#L23430)
- [`document\binary\mpack_store_i32`](../../docs/core_catalog/bindings/document.lm2#L23431)
- [`document\binary\mpack_store_i64`](../../docs/core_catalog/bindings/document.lm2#L23432)
- [`document\binary\mpack_store_i8`](../../docs/core_catalog/bindings/document.lm2#L23433)
- [`document\binary\mpack_write`](../../docs/core_catalog/bindings/document.lm2#L23520)
- [`document\binary\mpack_write_false`](../../docs/core_catalog/bindings/document.lm2#L23528) — Writes a boolean with value false.
- [`document\binary\mpack_write_i16`](../../docs/core_catalog/bindings/document.lm2#L23530) — Writes a 16-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i32`](../../docs/core_catalog/bindings/document.lm2#L23531) — Writes a 32-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i64`](../../docs/core_catalog/bindings/document.lm2#L23532) — Writes a 64-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i8`](../../docs/core_catalog/bindings/document.lm2#L23533) — Writes an 8-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_kv`](../../docs/core_catalog/bindings/document.lm2#L23535)
- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/bindings/document.lm2#L23542)
- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L23543) — Writes a timestamp with the given number of seconds (and zero nanoseconds).
- [`document\binary\mpack_write_true`](../../docs/core_catalog/bindings/document.lm2#L23545) — Writes a boolean with value true.
- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/bindings/document.lm2#L23551) — Writes a string, ensuring that it is valid UTF-8.
- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/bindings/document.lm2#L23554)
- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L23555)
- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/bindings/document.lm2#L23556)
- [`document\binary\mpack_writer_error`](../../docs/core_catalog/bindings/document.lm2#L23559) — Queries the error state of the MPack writer.
- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/bindings/document.lm2#L23560) — Places the writer in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/bindings/document.lm2#L23561) — Flushes any buffered data to the underlying stream.
- [`document\binary\mpack_writer_init`](../../docs/core_catalog/bindings/document.lm2#L23562) — Initializes an MPack writer with the given buffer.
- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/bindings/document.lm2#L23563) — Initializes an MPack writer directly into an error state.
- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/bindings/document.lm2#L23564)
- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/bindings/document.lm2#L23565) — Initializes an MPack writer that writes to a file.
- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/bindings/document.lm2#L23566) — Initializes an MPack writer using a growable buffer.
- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L23567) — Initializes an MPack writer that writes to a libc FILE.
- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L23569) — Sets the error function to call when an error is flagged on the writer.
- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/bindings/document.lm2#L23570) — Sets the flush function to write out the data when the buffer is full.
- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L23571) — Sets the teardown function to call when the writer is destroyed.
- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/bindings/document.lm2#L23572) — Sets the version of the MessagePack spec that will be generated.
- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/bindings/document.lm2#L23574)
- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/bindings/document.lm2#L23575)
- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/bindings/document.lm2#L23576)
- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/bindings/document.lm2#L23577)
- [`document\binary\pb_encode`](../../docs/core_catalog/bindings/document.lm2#L23590)
- [`document\binary\pb_encode_ex`](../../docs/core_catalog/bindings/document.lm2#L23591)
- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L23592)
- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L23593)
- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/bindings/document.lm2#L23596)
- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/bindings/document.lm2#L23608)
- [`document\binary\pb_write`](../../docs/core_catalog/bindings/document.lm2#L23616)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
