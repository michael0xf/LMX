# Decoding and reading — 2

Decoding and reading — the MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_nanopb.lmx) |

<a id="purpose-read"></a>
## Decoding and reading

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/catalog/archives_mpack.lmx#L161) — Reads a signed int.
- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L162) — Reads a signed integer, ensuring that it exactly matches the given value.
- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L163) — Reads an int, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L164) — Reads a signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L165) — Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.
- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L166) — Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.
- [`document\binary\mpack_expect_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L167) — Reads the start of a map, returning its element count.
- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L168) — Reads the start of a map of the exact size given.
- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L169) — Reads the start of a map with a number of elements at most max_count, returning its element count.
- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L170) — Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.
- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L171) — Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.
- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L172) — Reads the start of a map with a number of elements in the given range, returning its element count.
- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L173) — Reads a nil, raising mpack_error_type if the value is not nil.
- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L174) — Reads a double as a raw uint64_t.
- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L175) — Reads a float as a raw uint32_t.
- [`document\binary\mpack_expect_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L176) — Reads the start of a string, returning its size in bytes.
- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L177) — Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.
- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/catalog/archives_mpack.lmx#L178) — Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)
- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L179) — Reads a string, ensuring it exactly matches the given string.
- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L180) — Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)
- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L181) — Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.
- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L182)
- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/catalog/archives_mpack.lmx#L183) — Reads a timestamp in seconds, truncating the nanoseconds (if any).
- [`document\binary\mpack_expect_true`](../../docs/core_catalog/catalog/archives_mpack.lmx#L184) — Reads a boolean, raising mpack_error_type if its value is not true.
- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L185) — Reads a 16-bit unsigned integer.
- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L186) — Reads a 16-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L187) — Reads a 16-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L188) — Reads a 32-bit unsigned integer.
- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L189) — Reads a 32-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L190) — Reads a 32-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L191) — Reads a 64-bit unsigned integer.
- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L192) — Reads a 64-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L193) — Reads a 64-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L194) — Reads an 8-bit unsigned integer.
- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L195) — Reads an 8-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L196) — Reads an 8-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/catalog/archives_mpack.lmx#L197) — Reads an unsigned int.
- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L198) — Reads an unsigned integer, ensuring that it exactly matches the given value.
- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L199) — Reads an unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L200) — Reads an unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L201) — Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.
- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L202) — Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L203) — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_load_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L210)
- [`document\binary\mpack_load_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L211)
- [`document\binary\mpack_load_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L212)
- [`document\binary\mpack_load_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L213)
- [`document\binary\mpack_load_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L214)
- [`document\binary\mpack_load_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L215)
- [`document\binary\mpack_load_u16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L216)
- [`document\binary\mpack_load_u32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L217)
- [`document\binary\mpack_load_u64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L218)
- [`document\binary\mpack_load_u8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L219)
- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L297) — Parses the next MessagePack object header (an MPack tag) without advancing the reader.
- [`document\binary\mpack_print`](../../docs/core_catalog/catalog/archives_mpack.lmx#L298)
- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/catalog/archives_mpack.lmx#L302)
- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L303)
- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L304)
- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/catalog/archives_mpack.lmx#L305)
- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L308)
- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L309) — Reads bytes from a string, binary blob or extension object, copying them into the given buffer.
- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L310) — Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.
- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/catalog/archives_mpack.lmx#L311)
- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/catalog/archives_mpack.lmx#L312) — Reads bytes from a string, binary blob or extension object in-place in the buffer.
- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L313) — Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.
- [`document\binary\mpack_read_native`](../../docs/core_catalog/catalog/archives_mpack.lmx#L314)
- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/catalog/archives_mpack.lmx#L315)
- [`document\binary\mpack_read_tag`](../../docs/core_catalog/catalog/archives_mpack.lmx#L316) — Reads a MessagePack object header (an MPack tag.)
- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/catalog/archives_mpack.lmx#L317) — Reads a timestamp contained in an ext object of the given size, closing the ext type.
- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L318) — Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.
- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L319) — Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.
- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/catalog/archives_mpack.lmx#L320) — Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8.
- [`document\binary\mpack_reader_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L321)
- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L322) — Cleans up the MPack reader, ensuring that all compound elements have been completely read.
- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/catalog/archives_mpack.lmx#L323)
- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/catalog/archives_mpack.lmx#L324)
- [`document\binary\mpack_reader_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L325) — Queries the error state of the MPack reader.
- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L328) — Places the reader in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L329) — Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.
- [`document\binary\mpack_reader_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L330) — Initializes an MPack reader with the given buffer.
- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L331) — Initializes an MPack reader to parse a pre-loaded contiguous chunk of data.
- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L332) — Initializes an MPack reader directly into an error state.
- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L333)
- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/catalog/archives_mpack.lmx#L334) — Initializes an MPack reader that reads from a file.
- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/catalog/archives_mpack.lmx#L338) — Initializes an MPack reader that reads from a libc FILE.
- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/catalog/archives_mpack.lmx#L339)
- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L340) — Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.
- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/catalog/archives_mpack.lmx#L341) — Sets the error function to call when an error is flagged on the reader.
- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/catalog/archives_mpack.lmx#L342) — Sets the fill function to refill the data buffer when it runs out of data.
- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/catalog/archives_mpack.lmx#L343) — Sets the skip function to discard bytes from the source stream.
- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/catalog/archives_mpack.lmx#L344) — Sets the teardown function to call when the reader is destroyed.
- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L347)
- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L348)
- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L349)
- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/catalog/archives_mpack.lmx#L350)
- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/catalog/archives_mpack.lmx#L353)
- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/catalog/archives_mpack.lmx#L354) — Skips bytes from the underlying stream.
- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L220)
- [`document\binary\pb_decode`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L221)
- [`document\binary\pb_decode_bool`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L222)
- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L225)
- [`document\binary\pb_decode_ex`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L226)
- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L227)
- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L228)
- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L231)
- [`document\binary\pb_decode_tag`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L232)
- [`document\binary\pb_decode_varint`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L234)
- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L235)
- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L260)
- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L261)
- [`document\binary\pb_read`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L264)
- [`document\binary\pb_release`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L266)
- [`document\binary\pb_skip_field`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L267)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
