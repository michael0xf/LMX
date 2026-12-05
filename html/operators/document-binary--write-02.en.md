# Encoding and writing — 2

Encoding and writing — the CMP, MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_nanopb.lmx) |

<a id="purpose-write"></a>
## Encoding and writing

- [`document\binary\cmp_write_fixext16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L178)
- [`document\binary\cmp_write_fixext1_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L179)
- [`document\binary\cmp_write_fixext2`](../../docs/core_catalog/catalog/archives_cmp.lmx#L180)
- [`document\binary\cmp_write_fixext2_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L181)
- [`document\binary\cmp_write_fixext4`](../../docs/core_catalog/catalog/archives_cmp.lmx#L182)
- [`document\binary\cmp_write_fixext4_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L183)
- [`document\binary\cmp_write_fixext8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L184)
- [`document\binary\cmp_write_fixext8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L185)
- [`document\binary\cmp_write_fixmap`](../../docs/core_catalog/catalog/archives_cmp.lmx#L186)
- [`document\binary\cmp_write_fixstr`](../../docs/core_catalog/catalog/archives_cmp.lmx#L187)
- [`document\binary\cmp_write_fixstr_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L188)
- [`document\binary\cmp_write_float`](../../docs/core_catalog/catalog/archives_cmp.lmx#L189)
- [`document\binary\cmp_write_integer`](../../docs/core_catalog/catalog/archives_cmp.lmx#L191)
- [`document\binary\cmp_write_map`](../../docs/core_catalog/catalog/archives_cmp.lmx#L192)
- [`document\binary\cmp_write_map16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L193)
- [`document\binary\cmp_write_map32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L194)
- [`document\binary\cmp_write_nfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L195)
- [`document\binary\cmp_write_nil`](../../docs/core_catalog/catalog/archives_cmp.lmx#L196)
- [`document\binary\cmp_write_object`](../../docs/core_catalog/catalog/archives_cmp.lmx#L197)
- [`document\binary\cmp_write_object_v4`](../../docs/core_catalog/catalog/archives_cmp.lmx#L198)
- [`document\binary\cmp_write_pfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L199)
- [`document\binary\cmp_write_s16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L200)
- [`document\binary\cmp_write_s32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L201)
- [`document\binary\cmp_write_s64`](../../docs/core_catalog/catalog/archives_cmp.lmx#L202)
- [`document\binary\cmp_write_s8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L203)
- [`document\binary\cmp_write_sfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L204)
- [`document\binary\cmp_write_str`](../../docs/core_catalog/catalog/archives_cmp.lmx#L207)
- [`document\binary\cmp_write_str16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L208)
- [`document\binary\cmp_write_str16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L209)
- [`document\binary\cmp_write_str32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L210)
- [`document\binary\cmp_write_str32_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L211)
- [`document\binary\cmp_write_str8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L212)
- [`document\binary\cmp_write_str8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L213)
- [`document\binary\cmp_write_str_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L214)
- [`document\binary\cmp_write_str_marker_v4`](../../docs/core_catalog/catalog/archives_cmp.lmx#L215)
- [`document\binary\cmp_write_str_v4`](../../docs/core_catalog/catalog/archives_cmp.lmx#L216)
- [`document\binary\cmp_write_true`](../../docs/core_catalog/catalog/archives_cmp.lmx#L217)
- [`document\binary\cmp_write_u16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L218)
- [`document\binary\cmp_write_u32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L219)
- [`document\binary\cmp_write_u64`](../../docs/core_catalog/catalog/archives_cmp.lmx#L220)
- [`document\binary\cmp_write_u8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L221)
- [`document\binary\cmp_write_u8_as_bool`](../../docs/core_catalog/catalog/archives_cmp.lmx#L222)
- [`document\binary\cmp_write_ufix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L223)
- [`document\binary\cmp_write_uinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L225)
- [`document\binary\mpack_build_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L102) — Starts building an array.
- [`document\binary\mpack_build_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L103) — Starts building a map.
- [`document\binary\mpack_builder_compound_pop`](../../docs/core_catalog/catalog/archives_mpack.lmx#L104)
- [`document\binary\mpack_builder_compound_push`](../../docs/core_catalog/catalog/archives_mpack.lmx#L105)
- [`document\binary\mpack_complete_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L106) — Completes an array being built.
- [`document\binary\mpack_complete_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L107) — Completes a map being built.
- [`document\binary\mpack_finish_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L204) — Finishes writing an array.
- [`document\binary\mpack_finish_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L205) — Finishes writing a binary blob.
- [`document\binary\mpack_finish_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L206) — Finishes writing an extended type binary data blob.
- [`document\binary\mpack_finish_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L207) — Finishes writing a map.
- [`document\binary\mpack_finish_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L208) — Finishes writing a string.
- [`document\binary\mpack_finish_type`](../../docs/core_catalog/catalog/archives_mpack.lmx#L209) — Finishes writing the given compound type.
- [`document\binary\mpack_print_append`](../../docs/core_catalog/catalog/archives_mpack.lmx#L299)
- [`document\binary\mpack_print_append_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L300)
- [`document\binary\mpack_start_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L355)
- [`document\binary\mpack_start_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L356) — Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.
- [`document\binary\mpack_start_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L357) — Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.
- [`document\binary\mpack_start_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L358)
- [`document\binary\mpack_start_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L359) — Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.
- [`document\binary\mpack_store_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L360)
- [`document\binary\mpack_store_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L361)
- [`document\binary\mpack_store_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L362)
- [`document\binary\mpack_store_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L363)
- [`document\binary\mpack_store_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L364)
- [`document\binary\mpack_store_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L365)
- [`document\binary\mpack_store_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L366)
- [`document\binary\mpack_store_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L367)
- [`document\binary\mpack_store_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L368)
- [`document\binary\mpack_store_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L369)
- [`document\binary\mpack_write`](../../docs/core_catalog/catalog/archives_mpack.lmx#L456)
- [`document\binary\mpack_write_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L457) — Writes a binary blob.
- [`document\binary\mpack_write_bool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L458)
- [`document\binary\mpack_write_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L459) — Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.
- [`document\binary\mpack_write_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L460) — Writes a null-terminated string. (The null-terminator is not written.)
- [`document\binary\mpack_write_cstr_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L461) — Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)
- [`document\binary\mpack_write_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L462)
- [`document\binary\mpack_write_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L463) — Writes an extension type.
- [`document\binary\mpack_write_false`](../../docs/core_catalog/catalog/archives_mpack.lmx#L464) — Writes a boolean with value false.
- [`document\binary\mpack_write_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L465)
- [`document\binary\mpack_write_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L466) — Writes a 16-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L467) — Writes a 32-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L468) — Writes a 64-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L469) — Writes an 8-bit integer in the most efficient packing available.
- [`document\binary\mpack_write_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L470) — Writes an integer in the most efficient packing available.
- [`document\binary\mpack_write_kv`](../../docs/core_catalog/catalog/archives_mpack.lmx#L472)
- [`document\binary\mpack_write_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L473)
- [`document\binary\mpack_write_object_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L474) — Write a pre-encoded messagepack object
- [`document\binary\mpack_write_raw_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L475) — Writes a double from a raw uint64_t.
- [`document\binary\mpack_write_raw_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L476) — Writes a float from a raw uint32_t.
- [`document\binary\mpack_write_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L477)
- [`document\binary\mpack_write_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L478) — Writes a MessagePack object header (an MPack Tag.)
- [`document\binary\mpack_write_timestamp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L479)
- [`document\binary\mpack_write_timestamp_seconds`](../../docs/core_catalog/catalog/archives_mpack.lmx#L480) — Writes a timestamp with the given number of seconds (and zero nanoseconds).
- [`document\binary\mpack_write_timestamp_struct`](../../docs/core_catalog/catalog/archives_mpack.lmx#L481)
- [`document\binary\mpack_write_true`](../../docs/core_catalog/catalog/archives_mpack.lmx#L482) — Writes a boolean with value true.
- [`document\binary\mpack_write_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L483) — Writes an 16-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L484) — Writes an 32-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L485) — Writes an 64-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L486) — Writes an 8-bit unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L487) — Writes an unsigned integer in the most efficient packing available.
- [`document\binary\mpack_write_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L488) — Writes a string, ensuring that it is valid UTF-8.
- [`document\binary\mpack_write_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L489) — Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)
- [`document\binary\mpack_write_utf8_cstr_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L490) — Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)
- [`document\binary\mpack_writer_buffer_left`](../../docs/core_catalog/catalog/archives_mpack.lmx#L491)
- [`document\binary\mpack_writer_buffer_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L492)
- [`document\binary\mpack_writer_buffer_used`](../../docs/core_catalog/catalog/archives_mpack.lmx#L493)
- [`document\binary\mpack_writer_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L494)
- [`document\binary\mpack_writer_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L495) — Cleans up the MPack writer, flushing and closing the underlying stream, if any.
- [`document\binary\mpack_writer_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L496) — Queries the error state of the MPack writer.
- [`document\binary\mpack_writer_flag_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L498) — Places the writer in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_writer_flush_message`](../../docs/core_catalog/catalog/archives_mpack.lmx#L499) — Flushes any buffered data to the underlying stream.
- [`document\binary\mpack_writer_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L501) — Initializes an MPack writer with the given buffer.
- [`document\binary\mpack_writer_init_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L502) — Initializes an MPack writer directly into an error state.
- [`document\binary\mpack_writer_init_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L503)
- [`document\binary\mpack_writer_init_filename`](../../docs/core_catalog/catalog/archives_mpack.lmx#L504) — Initializes an MPack writer that writes to a file.
- [`document\binary\mpack_writer_init_growable`](../../docs/core_catalog/catalog/archives_mpack.lmx#L505) — Initializes an MPack writer using a growable buffer.
- [`document\binary\mpack_writer_init_stdfile`](../../docs/core_catalog/catalog/archives_mpack.lmx#L509) — Initializes an MPack writer that writes to a libc FILE.
- [`document\binary\mpack_writer_set_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L510) — Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.
- [`document\binary\mpack_writer_set_error_handler`](../../docs/core_catalog/catalog/archives_mpack.lmx#L511) — Sets the error function to call when an error is flagged on the writer.
- [`document\binary\mpack_writer_set_flush`](../../docs/core_catalog/catalog/archives_mpack.lmx#L512) — Sets the flush function to write out the data when the buffer is full.
- [`document\binary\mpack_writer_set_teardown`](../../docs/core_catalog/catalog/archives_mpack.lmx#L513) — Sets the teardown function to call when the writer is destroyed.
- [`document\binary\mpack_writer_set_version`](../../docs/core_catalog/catalog/archives_mpack.lmx#L514) — Sets the version of the MessagePack spec that will be generated.
- [`document\binary\mpack_writer_track_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L516)
- [`document\binary\mpack_writer_track_pop`](../../docs/core_catalog/catalog/archives_mpack.lmx#L517)
- [`document\binary\mpack_writer_track_pop_builder`](../../docs/core_catalog/catalog/archives_mpack.lmx#L518)
- [`document\binary\mpack_writer_track_push`](../../docs/core_catalog/catalog/archives_mpack.lmx#L519)
- [`document\binary\mpack_writer_track_push_builder`](../../docs/core_catalog/catalog/archives_mpack.lmx#L520)
- [`document\binary\pb_encode`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L238)
- [`document\binary\pb_encode_ex`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L240)
- [`document\binary\pb_encode_fixed32`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L241)
- [`document\binary\pb_encode_fixed64`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L242)
- [`document\binary\pb_encode_float_as_double`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L243)
- [`document\binary\pb_encode_string`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L245)
- [`document\binary\pb_encode_submessage`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L246)
- [`document\binary\pb_encode_svarint`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L247)
- [`document\binary\pb_encode_tag`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L248)
- [`document\binary\pb_encode_tag_for_field`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L249)
- [`document\binary\pb_encode_varint`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L250)
- [`document\binary\pb_get_encoded_size`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L259)
- [`document\binary\pb_ostream_from_buffer`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L263)
- [`document\binary\pb_write`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L269)

<a id="example-capi_c147d1fb808842eb"></a>
### Example: `document\binary\pb_encode_varint`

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

[Example and result check](../../docs/core_catalog/bindings/archives_nanopb.help.lmx)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
