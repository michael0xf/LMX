# Encoding and writing — 2

Encoding and writing — the CMP, MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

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

- `document\binary\cmp_write_map`
- `document\binary\cmp_write_map16`
- `document\binary\cmp_write_map32`
- `document\binary\mpack_finish_array` — Finishes writing an array.
- `document\binary\mpack_finish_map` — Finishes writing a map.
- `document\binary\mpack_start_array`
- `document\binary\mpack_start_map`

### Numbers and booleans

- `document\binary\cmp_write_float`
- `document\binary\cmp_write_integer`
- `document\binary\cmp_write_s16`
- `document\binary\cmp_write_s32`
- `document\binary\cmp_write_s64`
- `document\binary\cmp_write_s8`
- `document\binary\cmp_write_u16`
- `document\binary\cmp_write_u32`
- `document\binary\cmp_write_u64`
- `document\binary\cmp_write_u8`
- `document\binary\cmp_write_u8_as_bool`
- `document\binary\cmp_write_uinteger`
- `document\binary\mpack_print_append`
- `document\binary\mpack_print_append_cstr`
- `document\binary\mpack_store_double`
- `document\binary\mpack_store_float`
- `document\binary\mpack_store_u16`
- `document\binary\mpack_store_u32`
- `document\binary\mpack_store_u64`
- `document\binary\mpack_store_u8`
- `document\binary\mpack_write_bool`
- `document\binary\mpack_write_double`
- `document\binary\mpack_write_float`
- `document\binary\mpack_write_int` — Writes an integer in the most efficient packing available.
- `document\binary\mpack_write_raw_double` — Writes a double from a raw uint64_t.
- `document\binary\mpack_write_raw_float` — Writes a float from a raw uint32_t.
- `document\binary\mpack_write_u16` — Writes an 16-bit unsigned integer in the most efficient packing available.
- `document\binary\mpack_write_u32` — Writes an 32-bit unsigned integer in the most efficient packing available.
- `document\binary\mpack_write_u64` — Writes an 64-bit unsigned integer in the most efficient packing available.
- `document\binary\mpack_write_u8` — Writes an 8-bit unsigned integer in the most efficient packing available.
- `document\binary\mpack_write_uint` — Writes an unsigned integer in the most efficient packing available.
- `document\binary\pb_encode_float_as_double`
- `document\binary\pb_encode_svarint`
- `document\binary\pb_encode_varint`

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

- `document\binary\cmp_write_fixext16_marker`
- `document\binary\cmp_write_fixext1_marker`
- `document\binary\cmp_write_fixext2`
- `document\binary\cmp_write_fixext2_marker`
- `document\binary\cmp_write_fixext4`
- `document\binary\cmp_write_fixext4_marker`
- `document\binary\cmp_write_fixext8`
- `document\binary\cmp_write_fixext8_marker`
- `document\binary\cmp_write_fixstr`
- `document\binary\cmp_write_fixstr_marker`
- `document\binary\cmp_write_nil`
- `document\binary\cmp_write_str`
- `document\binary\cmp_write_str16`
- `document\binary\cmp_write_str16_marker`
- `document\binary\cmp_write_str32`
- `document\binary\cmp_write_str32_marker`
- `document\binary\cmp_write_str8`
- `document\binary\cmp_write_str8_marker`
- `document\binary\cmp_write_str_marker`
- `document\binary\cmp_write_str_marker_v4`
- `document\binary\cmp_write_str_v4`
- `document\binary\mpack_finish_bin` — Finishes writing a binary blob.
- `document\binary\mpack_finish_ext` — Finishes writing an extended type binary data blob.
- `document\binary\mpack_finish_str` — Finishes writing a string.
- `document\binary\mpack_start_bin` — Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.
- `document\binary\mpack_start_ext` — Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.
- `document\binary\mpack_start_str` — Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.
- `document\binary\mpack_write_bin` — Writes a binary blob.
- `document\binary\mpack_write_bytes` — Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.
- `document\binary\mpack_write_cstr` — Writes a null-terminated string. (The null-terminator is not written.)
- `document\binary\mpack_write_cstr_or_nil` — Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)
- `document\binary\mpack_write_ext` — Writes an extension type.
- `document\binary\mpack_write_nil`
- `document\binary\mpack_write_object_bytes` — Write a pre-encoded messagepack object
- `document\binary\mpack_write_str`
- `document\binary\mpack_write_tag` — Writes a MessagePack object header (an MPack Tag.)
- `document\binary\mpack_write_timestamp_struct`
- `document\binary\mpack_write_utf8_cstr` — Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)
- `document\binary\mpack_write_utf8_cstr_or_nil` — Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)
- `document\binary\mpack_writer_context`
- `document\binary\mpack_writer_destroy` — Cleans up the MPack writer, flushing and closing the underlying stream, if any.
- `document\binary\mpack_writer_set_context` — Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.
- `document\binary\mpack_writer_track_bytes`
- `document\binary\pb_encode_string`
- `document\binary\pb_encode_tag`
- `document\binary\pb_encode_tag_for_field`
- `document\binary\pb_ostream_from_buffer`

### State, buffers and completion

- `document\binary\cmp_write_fixmap`
- `document\binary\cmp_write_nfix`
- `document\binary\cmp_write_object`
- `document\binary\cmp_write_object_v4`
- `document\binary\cmp_write_pfix`
- `document\binary\cmp_write_sfix`
- `document\binary\cmp_write_true`
- `document\binary\cmp_write_ufix`
- `document\binary\mpack_build_array` — Starts building an array.
- `document\binary\mpack_build_map` — Starts building a map.
- `document\binary\mpack_builder_compound_pop`
- `document\binary\mpack_builder_compound_push`
- `document\binary\mpack_complete_array` — Completes an array being built.
- `document\binary\mpack_complete_map` — Completes a map being built.
- `document\binary\mpack_finish_type` — Finishes writing the given compound type.
- `document\binary\mpack_store_i16`
- `document\binary\mpack_store_i32`
- `document\binary\mpack_store_i64`
- `document\binary\mpack_store_i8`
- `document\binary\mpack_write`
- `document\binary\mpack_write_false` — Writes a boolean with value false.
- `document\binary\mpack_write_i16` — Writes a 16-bit integer in the most efficient packing available.
- `document\binary\mpack_write_i32` — Writes a 32-bit integer in the most efficient packing available.
- `document\binary\mpack_write_i64` — Writes a 64-bit integer in the most efficient packing available.
- `document\binary\mpack_write_i8` — Writes an 8-bit integer in the most efficient packing available.
- `document\binary\mpack_write_kv`
- `document\binary\mpack_write_timestamp`
- `document\binary\mpack_write_timestamp_seconds` — Writes a timestamp with the given number of seconds (and zero nanoseconds).
- `document\binary\mpack_write_true` — Writes a boolean with value true.
- `document\binary\mpack_write_utf8` — Writes a string, ensuring that it is valid UTF-8.
- `document\binary\mpack_writer_buffer_left`
- `document\binary\mpack_writer_buffer_size`
- `document\binary\mpack_writer_buffer_used`
- `document\binary\mpack_writer_error` — Queries the error state of the MPack writer.
- `document\binary\mpack_writer_flag_error` — Places the writer in the given error state, calling the error callback if one is set.
- `document\binary\mpack_writer_flush_message` — Flushes any buffered data to the underlying stream.
- `document\binary\mpack_writer_init` — Initializes an MPack writer with the given buffer.
- `document\binary\mpack_writer_init_error` — Initializes an MPack writer directly into an error state.
- `document\binary\mpack_writer_init_file`
- `document\binary\mpack_writer_init_filename` — Initializes an MPack writer that writes to a file.
- `document\binary\mpack_writer_init_growable` — Initializes an MPack writer using a growable buffer.
- `document\binary\mpack_writer_init_stdfile` — Initializes an MPack writer that writes to a libc FILE.
- `document\binary\mpack_writer_set_error_handler` — Sets the error function to call when an error is flagged on the writer.
- `document\binary\mpack_writer_set_flush` — Sets the flush function to write out the data when the buffer is full.
- `document\binary\mpack_writer_set_teardown` — Sets the teardown function to call when the writer is destroyed.
- `document\binary\mpack_writer_set_version` — Sets the version of the MessagePack spec that will be generated.
- `document\binary\mpack_writer_track_pop`
- `document\binary\mpack_writer_track_pop_builder`
- `document\binary\mpack_writer_track_push`
- `document\binary\mpack_writer_track_push_builder`
- `document\binary\pb_encode`
- `document\binary\pb_encode_ex`
- `document\binary\pb_encode_fixed32`
- `document\binary\pb_encode_fixed64`
- `document\binary\pb_encode_submessage`
- `document\binary\pb_get_encoded_size`
- `document\binary\pb_write`

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
