# Decoding and reading — 2

Decoding and reading — the MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-read"></a>
## Decoding and reading

Decoding advances through input bytes and checks the expected type. MPack expect variants can also check bounds or an exact value; QCBOR can enter a container and select a map field by label.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `max_count`, `count`, `min_count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `substream` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_map`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4466) — Reads the start of a map, returning its element count.
- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4478) — Reads the start of a map of the exact size given.
- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4491) — Reads the start of a map with a number of elements at most max_count, returning its element count.
- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4504) — Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.
- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4518) — Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.
- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4531) — Reads the start of a map with a number of elements in the given range, returning its element count.
- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L360)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `max_value`, `min_value`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest`, `data`, `buffer`, `size`, `data_size`, `buffer_size` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4385) — Reads a signed int.
- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4397) — Reads a signed integer, ensuring that it exactly matches the given value.
- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4410) — Reads an int, ensuring that it is at least zero and at most max_value.
- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4423) — Reads a signed integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4452) — Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.
- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4557) — Reads a double as a raw uint64_t.
- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4569) — Reads a float as a raw uint32_t.
- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4696) — Reads a 16-bit unsigned integer.
- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4708) — Reads a 16-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4721) — Reads a 16-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4735) — Reads a 32-bit unsigned integer.
- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4747) — Reads a 32-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4760) — Reads a 32-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4774) — Reads a 64-bit unsigned integer.
- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4786) — Reads a 64-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4799) — Reads a 64-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4813) — Reads an 8-bit unsigned integer.
- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4825) — Reads an 8-bit unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4838) — Reads an 8-bit unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4852) — Reads an unsigned int.
- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4864) — Reads an unsigned integer, ensuring that it exactly matches the given value.
- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4877) — Reads an unsigned integer, ensuring that it is at most max_value.
- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4890) — Reads an unsigned integer, ensuring that it falls within the given range.
- [`document\binary\mpack_load_double`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5018)
- [`document\binary\mpack_load_float`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5030)
- [`document\binary\mpack_load_u16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5090)
- [`document\binary\mpack_load_u32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5102)
- [`document\binary\mpack_load_u64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5114)
- [`document\binary\mpack_load_u8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5126)
- [`document\binary\mpack_print`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6111)
- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6151)
- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6166)
- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6181)
- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6195)
- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6234)
- [`document\binary\pb_decode_bool`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L387)
- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L400)
- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L454)
- [`document\binary\pb_decode_varint`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L482)
- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L495)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `buf`, `maxsize`, `byte_count`, `buffer_size`, `size`, `bufsize`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |
| `substream`, `wire_type`, `eof` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4437) — Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.
- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4545) — Reads a nil, raising mpack_error_type if the value is not nil.
- [`document\binary\mpack_expect_str`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4581) — Reads the start of a string, returning its size in bytes.
- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4593) — Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.
- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4607) — Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)
- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4620) — Reads a string, ensuring it exactly matches the given string.
- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4634) — Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)
- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4647) — Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.
- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4918) — Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.
- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4932) — Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end.
- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6099) — Parses the next MessagePack object header (an MPack tag) without advancing the reader.
- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6248) — Reads bytes from a string, binary blob or extension object, copying them into the given buffer.
- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6262) — Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.
- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6275)
- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6289) — Reads bytes from a string, binary blob or extension object in-place in the buffer.
- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6302) — Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.
- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6331)
- [`document\binary\mpack_read_tag`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6345) — Reads a MessagePack object header (an MPack tag.)
- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6384) — Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.
- [`document\binary\mpack_reader_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6412)
- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6424) — Cleans up the MPack reader, ensuring that all compound elements have been completely read.
- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6449)
- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6595) — Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.
- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6660)
- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6697)
- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6736)
- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6749) — Skips bytes from the underlying stream.
- [`document\binary\pb_decode_tag`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L467)
- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L776)
- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L789)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `buf`, `dest`, `data`, `size`, `buffer`, `bufsize`, `byte_count` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |
| `fields`, `dest_struct`, `error`, `wire_type`, `fill`, `skip`, `teardown`, `error_fn` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4660)
- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4672) — Reads a timestamp in seconds, truncating the nanoseconds (if any).
- [`document\binary\mpack_expect_true`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4684) — Reads a boolean, raising mpack_error_type if its value is not true.
- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L4904) — Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.
- [`document\binary\mpack_load_i16`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5042)
- [`document\binary\mpack_load_i32`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5054)
- [`document\binary\mpack_load_i64`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5066)
- [`document\binary\mpack_load_i8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L5078)
- [`document\binary\mpack_read_native`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6317)
- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6357) — Reads a timestamp contained in an ext object of the given size, closing the ext type.
- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6370) — Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.
- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6399) — Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8.
- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6436)
- [`document\binary\mpack_reader_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6462) — Queries the error state of the MPack reader.
- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6474) — Places the reader in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6487) — Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.
- [`document\binary\mpack_reader_init`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6500) — Initializes an MPack reader with the given buffer.
- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6515) — Initializes an MPack reader to parse a pre-loaded contiguous chunk of data.
- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6529) — Initializes an MPack reader directly into an error state.
- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6542)
- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6555) — Initializes an MPack reader that reads from a file.
- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6568) — Initializes an MPack reader that reads from a libc FILE.
- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6582)
- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6608) — Sets the error function to call when an error is flagged on the reader.
- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6621) — Sets the fill function to refill the data buffer when it runs out of data.
- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6634) — Sets the skip function to discard bytes from the source stream.
- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6647) — Sets the teardown function to call when the reader is destroyed.
- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6673)
- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6685)
- [`document\binary\pb_decode`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L373)
- [`document\binary\pb_decode_ex`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L413)
- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L428)
- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L441)
- [`document\binary\pb_read`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L815)
- [`document\binary\pb_release`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L829)
- [`document\binary\pb_skip_field`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L842)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
