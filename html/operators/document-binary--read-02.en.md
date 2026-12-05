# Decoding and reading — 2

Decoding and reading — the MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-read"></a>
## Decoding and reading

Decoding advances through input bytes and checks the expected type. MPack expect variants can also check bounds or an exact value; QCBOR can enter a container and select a map field by label.

### Containers and map fields

- `document\binary\mpack_expect_map` — Reads the start of a map, returning its element count.
- `document\binary\mpack_expect_map_match` — Reads the start of a map of the exact size given.
- `document\binary\mpack_expect_map_max` — Reads the start of a map with a number of elements at most max_count, returning its element count.
- `document\binary\mpack_expect_map_max_or_nil` — Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.
- `document\binary\mpack_expect_map_or_nil` — Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.
- `document\binary\mpack_expect_map_range` — Reads the start of a map with a number of elements in the given range, returning its element count.
- `document\binary\pb_close_string_substream`

### Numbers and booleans

- `document\binary\mpack_expect_int` — Reads a signed int.
- `document\binary\mpack_expect_int_match` — Reads a signed integer, ensuring that it exactly matches the given value.
- `document\binary\mpack_expect_int_max` — Reads an int, ensuring that it is at least zero and at most max_value.
- `document\binary\mpack_expect_int_range` — Reads a signed integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_key_uint` — Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.
- `document\binary\mpack_expect_raw_double` — Reads a double as a raw uint64_t.
- `document\binary\mpack_expect_raw_float` — Reads a float as a raw uint32_t.
- `document\binary\mpack_expect_u16` — Reads a 16-bit unsigned integer.
- `document\binary\mpack_expect_u16_max` — Reads a 16-bit unsigned integer, ensuring that it is at most max_value.
- `document\binary\mpack_expect_u16_range` — Reads a 16-bit unsigned integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_u32` — Reads a 32-bit unsigned integer.
- `document\binary\mpack_expect_u32_max` — Reads a 32-bit unsigned integer, ensuring that it is at most max_value.
- `document\binary\mpack_expect_u32_range` — Reads a 32-bit unsigned integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_u64` — Reads a 64-bit unsigned integer.
- `document\binary\mpack_expect_u64_max` — Reads a 64-bit unsigned integer, ensuring that it is at most max_value.
- `document\binary\mpack_expect_u64_range` — Reads a 64-bit unsigned integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_u8` — Reads an 8-bit unsigned integer.
- `document\binary\mpack_expect_u8_max` — Reads an 8-bit unsigned integer, ensuring that it is at most max_value.
- `document\binary\mpack_expect_u8_range` — Reads an 8-bit unsigned integer, ensuring that it falls within the given range.
- `document\binary\mpack_expect_uint` — Reads an unsigned int.
- `document\binary\mpack_expect_uint_match` — Reads an unsigned integer, ensuring that it exactly matches the given value.
- `document\binary\mpack_expect_uint_max` — Reads an unsigned integer, ensuring that it is at most max_value.
- `document\binary\mpack_expect_uint_range` — Reads an unsigned integer, ensuring that it falls within the given range.
- `document\binary\mpack_load_double`
- `document\binary\mpack_load_float`
- `document\binary\mpack_load_u16`
- `document\binary\mpack_load_u32`
- `document\binary\mpack_load_u64`
- `document\binary\mpack_load_u8`
- `document\binary\mpack_print`
- `document\binary\mpack_print_data_to_buffer`
- `document\binary\mpack_print_data_to_callback`
- `document\binary\mpack_print_data_to_file`
- `document\binary\mpack_print_data_to_stdout`
- `document\binary\mpack_print_stdfile_to_callback`
- `document\binary\pb_decode_bool`
- `document\binary\pb_decode_double_as_float`
- `document\binary\pb_decode_svarint`
- `document\binary\pb_decode_varint`
- `document\binary\pb_decode_varint32`

### Strings, bytes and special values

- `document\binary\mpack_expect_key_cstr` — Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.
- `document\binary\mpack_expect_nil` — Reads a nil, raising mpack_error_type if the value is not nil.
- `document\binary\mpack_expect_str` — Reads the start of a string, returning its size in bytes.
- `document\binary\mpack_expect_str_buf` — Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.
- `document\binary\mpack_expect_str_length` — Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)
- `document\binary\mpack_expect_str_match` — Reads a string, ensuring it exactly matches the given string.
- `document\binary\mpack_expect_str_max` — Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)
- `document\binary\mpack_expect_tag` — Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.
- `document\binary\mpack_expect_utf8_cstr` — Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.
- `document\binary\mpack_expect_utf8_cstr_alloc` — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end.
- `document\binary\mpack_peek_tag` — Parses the next MessagePack object header (an MPack tag) without advancing the reader.
- `document\binary\mpack_read_bytes` — Reads bytes from a string, binary blob or extension object, copying them into the given buffer.
- `document\binary\mpack_read_bytes_alloc` — Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.
- `document\binary\mpack_read_bytes_alloc_impl`
- `document\binary\mpack_read_bytes_inplace` — Reads bytes from a string, binary blob or extension object in-place in the buffer.
- `document\binary\mpack_read_cstr` — Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.
- `document\binary\mpack_read_native_straddle`
- `document\binary\mpack_read_tag` — Reads a MessagePack object header (an MPack tag.)
- `document\binary\mpack_read_utf8_cstr` — Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.
- `document\binary\mpack_reader_context`
- `document\binary\mpack_reader_destroy` — Cleans up the MPack reader, ensuring that all compound elements have been completely read.
- `document\binary\mpack_reader_ensure_straddle`
- `document\binary\mpack_reader_set_context` — Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.
- `document\binary\mpack_reader_track_bytes`
- `document\binary\mpack_reader_track_str_bytes_all`
- `document\binary\mpack_should_read_bytes_inplace`
- `document\binary\mpack_skip_bytes` — Skips bytes from the underlying stream.
- `document\binary\pb_decode_tag`
- `document\binary\pb_istream_from_buffer`
- `document\binary\pb_make_string_substream`

### State, buffers and completion

- `document\binary\mpack_expect_timestamp`
- `document\binary\mpack_expect_timestamp_truncate` — Reads a timestamp in seconds, truncating the nanoseconds (if any).
- `document\binary\mpack_expect_true` — Reads a boolean, raising mpack_error_type if its value is not true.
- `document\binary\mpack_expect_utf8` — Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.
- `document\binary\mpack_load_i16`
- `document\binary\mpack_load_i32`
- `document\binary\mpack_load_i64`
- `document\binary\mpack_load_i8`
- `document\binary\mpack_read_native`
- `document\binary\mpack_read_timestamp` — Reads a timestamp contained in an ext object of the given size, closing the ext type.
- `document\binary\mpack_read_utf8` — Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.
- `document\binary\mpack_read_utf8_inplace` — Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8.
- `document\binary\mpack_reader_ensure`
- `document\binary\mpack_reader_error` — Queries the error state of the MPack reader.
- `document\binary\mpack_reader_flag_error` — Places the reader in the given error state, calling the error callback if one is set.
- `document\binary\mpack_reader_flag_if_error` — Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.
- `document\binary\mpack_reader_init` — Initializes an MPack reader with the given buffer.
- `document\binary\mpack_reader_init_data` — Initializes an MPack reader to parse a pre-loaded contiguous chunk of data.
- `document\binary\mpack_reader_init_error` — Initializes an MPack reader directly into an error state.
- `document\binary\mpack_reader_init_file`
- `document\binary\mpack_reader_init_filename` — Initializes an MPack reader that reads from a file.
- `document\binary\mpack_reader_init_stdfile` — Initializes an MPack reader that reads from a libc FILE.
- `document\binary\mpack_reader_remaining`
- `document\binary\mpack_reader_set_error_handler` — Sets the error function to call when an error is flagged on the reader.
- `document\binary\mpack_reader_set_fill` — Sets the fill function to refill the data buffer when it runs out of data.
- `document\binary\mpack_reader_set_skip` — Sets the skip function to discard bytes from the source stream.
- `document\binary\mpack_reader_set_teardown` — Sets the teardown function to call when the reader is destroyed.
- `document\binary\mpack_reader_track_element`
- `document\binary\mpack_reader_track_peek_element`
- `document\binary\pb_decode`
- `document\binary\pb_decode_ex`
- `document\binary\pb_decode_fixed32`
- `document\binary\pb_decode_fixed64`
- `document\binary\pb_read`
- `document\binary\pb_release`
- `document\binary\pb_skip_field`

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
